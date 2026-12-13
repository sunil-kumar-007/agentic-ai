"""New-joiner catch-up 3 (Python, part 2). Run from the adv-genai folder.

    uv run pytest tests/test_nj3.py -k step1     one step at a time (step1 ... step7)
    uv run pytest tests/test_nj3.py              everything: 18 passed

The tests read YOUR files: mywork/nj3_client.py and, from step 4, mywork/nj3_api.py.
From step 6 they also need mywork/nj2_counter.py, the file of catch-up 2.
They start their own head office and call your service directly, so nothing needs to be
running. They need no key and no internet.
"""
import importlib.util
import socket
import sys
import threading
import time
import warnings
from pathlib import Path

import httpx
import pytest

with warnings.catch_warnings():          # the test client prints a harmless notice about its HTTP library
    warnings.simplefilter("ignore")
    from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parent.parent
MYWORK = ROOT / "mywork"
sys.path.insert(0, str(MYWORK))

RAVI = {"name": "Ravi", "monthly_income": 80000, "existing_emi": 10000,
        "credit_score": 720, "requested_emi": 15000, "amount": 500000}
MEERA = {"name": "Meera", "monthly_income": 40000, "existing_emi": 5000,
         "credit_score": 600, "requested_emi": 10000, "amount": 300000}
CATCH_UP = "Fell behind? README, New joiners: catch-up 3."


@pytest.fixture(scope="module")
def hq():
    """The tests' own copy of the head office, on a free port."""
    spec = importlib.util.spec_from_file_location("head_office", ROOT / "tools" / "head_office.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    server, base_url = module.start()
    server.base_url = base_url
    yield server
    server.shutdown()


@pytest.fixture(scope="module")
def cl():
    """Your nj3_client.py, loaded so that the tests can call its functions."""
    if not (MYWORK / "nj3_client.py").exists():
        pytest.fail(f"mywork/nj3_client.py not found. Create it in class (step 1). {CATCH_UP}")
    try:
        import nj3_client
    except Exception as e:
        pytest.fail(f"mywork/nj3_client.py stopped with {type(e).__name__}: {e}")
    return nj3_client


@pytest.fixture(scope="module")
def api():
    """Your nj3_api.py, loaded so that the tests can call your service."""
    if not (MYWORK / "nj3_api.py").exists():
        pytest.fail(f"mywork/nj3_api.py not found. It is created in step 4. {CATCH_UP}")
    try:
        import nj3_api
    except ModuleNotFoundError as e:
        if e.name == "nj2_counter":
            pytest.fail("nj3_api.py imports nj2_counter, the file of catch-up 2, and it is not in mywork. "
                        "Copy it:  copy catchup\\nj2\\step7\\nj2_counter.py mywork\\nj2_counter.py")
        pytest.fail(f"mywork/nj3_api.py stopped with ModuleNotFoundError: {e}")
    except Exception as e:
        pytest.fail(f"mywork/nj3_api.py stopped with {type(e).__name__}: {e}")
    return nj3_api


@pytest.fixture(scope="module")
def web(api):
    """A pretend browser that calls your service without a server."""
    if not hasattr(api, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in nj3_api.py yet. It is written in step 5.")
    return TestClient(api.app)


def need(module, name, step):
    """The function or class the test needs, or a plain message saying which step writes it."""
    if not hasattr(module, name):
        pytest.fail(f"{module.__name__}.py has nothing called {name} yet. It is written in step {step}. "
                    f"Check the spelling. {CATCH_UP}")
    return getattr(module, name)


def call(web, method, path, step, **kwargs):
    """Call an endpoint of your service. If it does not exist yet, say which step writes it."""
    response = getattr(web, method)(path, **kwargs)
    if response.status_code in (404, 405) and response.json().get("detail") in ("Not Found", "Method Not Allowed"):
        pytest.fail(f"{method.upper()} {path} is not in your service yet. It is written in step {step}. "
                    f"Check the spelling of the path. {CATCH_UP}")
    return response


# ---- Step 1: JSON -----------------------------------------------------------

def test_step1_read_id_takes_the_id_out_of_json_text(cl):
    read_id = need(cl, "read_id", 1)
    got = read_id('{"id": "APP-1001", "name": "Ravi", "amount": 500000, "status": "received"}')
    assert got is not None, "read_id gave back None. Did you write print where return is needed?"
    assert got == "APP-1001", f"read_id should give back only the id, APP-1001, but gave {got!r}"
    assert read_id('{"status": "received", "id": "APP-7"}') == "APP-7", \
        "read_id must read the id from the text it is given: json.loads(text), then the key id"


# ---- Step 2: a GET request --------------------------------------------------

def test_step2_get_rate_asks_the_head_office(cl, hq, monkeypatch):
    get_rate = need(cl, "get_rate", 2)
    monkeypatch.setattr(cl, "BASE_URL", hq.base_url)
    got = get_rate("USD")
    assert got is not None, "get_rate gave back None. Is the return line there?"
    assert got == pytest.approx(84.5), f"1 USD is 84.5 INR at the head office, but get_rate gave {got!r}"
    assert get_rate("EUR") == pytest.approx(91.2), "get_rate must send the currency it is given in params"


def test_step2_a_refusal_becomes_an_error(cl, hq, monkeypatch):
    get_rate = need(cl, "get_rate", 2)
    monkeypatch.setattr(cl, "BASE_URL", hq.base_url)
    with pytest.raises(httpx.HTTPStatusError):      # 404: no such currency
        get_rate("XYZ")
    monkeypatch.setattr(cl, "KEY", "wrong-key")
    with pytest.raises(httpx.HTTPStatusError):      # 401: the key is sent in the header and it is wrong
        get_rate("USD")


# ---- Step 3: a POST request, and what can go wrong --------------------------

def test_step3_a_good_application_gets_an_id(cl, hq, monkeypatch):
    send = need(cl, "send_application", 3)
    monkeypatch.setattr(cl, "BASE_URL", hq.base_url)
    got = send("Ravi", 500000)
    assert isinstance(got, str) and got.startswith("APP-"), \
        f"The head office answers with an id like APP-1001, but send_application gave {got!r}"


def test_step3_a_refused_application_gives_none_and_no_crash(cl, hq, monkeypatch, capsys):
    send = need(cl, "send_application", 3)
    monkeypatch.setattr(cl, "BASE_URL", hq.base_url)
    try:
        got = send("Meera", -5)
    except httpx.HTTPStatusError:
        pytest.fail("An amount of -5 gets 400 from the head office, and send_application let the error "
                    "through. Catch it:  except httpx.HTTPStatusError as e:")
    assert got is None, f"A refused application has no id, so send_application gives back None. It gave {got!r}"
    assert "400" in capsys.readouterr().out, "Print the status code of the refusal, so that a human can see it"


def test_step3_a_silent_head_office_gives_none_and_no_crash(cl, monkeypatch):
    send = need(cl, "send_application", 3)
    monkeypatch.setattr(cl, "BASE_URL", "http://127.0.0.1:9")     # nothing listens here
    try:
        got = send("Ravi", 500000)
    except httpx.ConnectError:
        pytest.fail("With the head office switched off, send_application crashed. "
                    "Catch it:  except httpx.ConnectError:")
    assert got is None, f"Nothing was sent, so send_application gives back None. It gave {got!r}"


# ---- Step 4: a form that checks itself (Pydantic) ---------------------------

def test_step4_the_form_converts_what_it_can(api):
    LoanForm = need(api, "LoanForm", 4)
    form = LoanForm(**{**RAVI, "monthly_income": "80000", "credit_score": "720"})
    assert form.monthly_income == 80000 and isinstance(form.monthly_income, float), \
        "monthly_income: float  turns the text \"80000\" into the number 80000.0"
    assert form.credit_score == 720 and isinstance(form.credit_score, int)
    assert form.model_dump() == {**RAVI, "monthly_income": 80000.0, "existing_emi": 10000.0,
                                 "requested_emi": 15000.0}, "the six boxes, in the order of the slide"


def test_step4_the_form_refuses_what_is_wrong(api):
    from pydantic import ValidationError
    LoanForm = need(api, "LoanForm", 4)
    wrong = [("monthly_income", 0, "gt=0"), ("existing_emi", -1, "ge=0"), ("credit_score", 950, "ge=300, le=900"),
             ("credit_score", 250, "ge=300, le=900"), ("requested_emi", 0, "gt=0"), ("amount", 0, "gt=0"),
             ("name", "", "min_length=1"), ("amount", "a lot", "amount: int")]
    for box, value, rule in wrong:
        try:
            LoanForm(**{**RAVI, box: value})
        except ValidationError:
            continue
        pytest.fail(f"A form with {box} = {value!r} was accepted. The rule for that box is  {rule}")
    with pytest.raises(ValidationError):
        LoanForm(name="Ravi")       # five boxes are missing


def test_step4_json_text_becomes_a_checked_form(api):
    LoanForm = need(api, "LoanForm", 4)
    text = ('{"name": "Meera", "monthly_income": 40000, "existing_emi": 5000, '
            '"credit_score": 600, "requested_emi": 10000, "amount": 300000}')
    form = LoanForm.model_validate_json(text)
    assert (form.name, form.credit_score, form.amount) == ("Meera", 600, 300000)


# ---- Step 5: a service with two GET endpoints (FastAPI) ---------------------

def test_step5_health(web):
    r = call(web, "get", "/health", 5)
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}, f"/health answered {r.json()}; it should answer {{'status': 'ok'}}"


def test_step5_a_known_product(web):
    r = call(web, "get", "/products/home", 5)
    assert r.status_code == 200
    assert r.json() == {"product": "home", "rate": 8.5}, f"/products/home answered {r.json()}"
    assert web.get("/products/car").json() == {"product": "car", "rate": 9.5}


def test_step5_an_unknown_product_is_404(web):
    call(web, "get", "/products/home", 5)
    r = web.get("/products/gold")
    assert r.status_code == 404, \
        f"/products/gold answered {r.status_code}; raise HTTPException(status_code=404, ...) when the name is not in PRODUCTS"
    assert "gold" in r.json()["detail"], "the detail should say which product was not found"


# ---- Step 6: POST /decide, and your client asks your own service ------------

def test_step6_decide_answers_with_the_rule_of_catch_up_2(web):
    r = call(web, "post", "/decide", 6, json=RAVI)
    assert r.status_code == 200, f"got {r.status_code}: {r.text}"
    assert r.json() == {"name": "Ravi", "foir": 0.31, "decision": "approved"}, f"got {r.json()}"
    assert web.post("/decide", json=MEERA).json()["decision"] == "rejected: credit score below 650"
    arjun = {**RAVI, "name": "Arjun", "monthly_income": 60000, "existing_emi": 20000,
             "credit_score": 750, "requested_emi": 25000}
    assert web.post("/decide", json=arjun).json() == \
        {"name": "Arjun", "foir": 0.75, "decision": "rejected: FOIR above 0.5"}


def test_step6_a_wrong_form_is_stopped_at_the_door_with_422(web):
    call(web, "post", "/decide", 6, json=RAVI)
    for bad in [{**RAVI, "monthly_income": 0}, {**RAVI, "credit_score": 950}, {"name": "Zoya"}]:
        r = web.post("/decide", json=bad)
        assert r.status_code == 422, (f"{bad} answered {r.status_code}; it should answer 422. "
                                      "Is the parameter written as  form: LoanForm ?")


def test_step6_your_client_asks_your_own_service(cl, api):
    import uvicorn
    ask_counter = need(cl, "ask_counter", 6)
    if not hasattr(api, "app"):
        pytest.fail("there is no  app = FastAPI(...)  in nj3_api.py yet. It is written in step 5.")
    with socket.socket() as s:                      # a free port for a real copy of your service
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(api.app, host="127.0.0.1", port=port, log_level="error"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    for _ in range(100):
        if server.started:
            break
        time.sleep(0.05)
    old = cl.COUNTER_URL if hasattr(cl, "COUNTER_URL") else None
    cl.COUNTER_URL = f"http://127.0.0.1:{port}"
    try:
        assert ask_counter(RAVI) == "approved", "ask_counter gives back the decision: response.json()[\"decision\"]"
        assert ask_counter(MEERA) == "rejected: credit score below 650"
        assert ask_counter({**RAVI, "monthly_income": 0}) == "refused at the door", \
            "When the service answers 422, ask_counter gives back the text  refused at the door"
    finally:
        cl.COUNTER_URL = old
        server.should_exit = True
        thread.join(timeout=5)


# ---- Step 7: an async endpoint that calls the head office -------------------

def test_step7_an_approved_form_is_sent_to_the_head_office(web, api, hq, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", hq.base_url, raising=False)
    before = hq.next_id
    r = call(web, "post", "/apply", 7, json=RAVI)
    assert r.status_code == 200, f"got {r.status_code}: {r.text}"
    body = r.json()
    assert body["name"] == "Ravi" and body["decision"] == "approved", f"got {body}"
    assert str(body["head_office_id"]).startswith("APP-"), \
        f"head_office_id should be the id the head office gave, like APP-1001. It was {body['head_office_id']!r}"
    assert hq.next_id == before + 1, "exactly one application should reach the head office"


def test_step7_a_rejected_form_is_not_sent(web, api, hq, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", hq.base_url, raising=False)
    before = hq.next_id
    r = call(web, "post", "/apply", 7, json=MEERA)
    assert r.status_code == 200, f"got {r.status_code}: {r.text}"
    assert r.json() == {"name": "Meera", "decision": "rejected: credit score below 650", "head_office_id": None}, \
        f"got {r.json()}"
    assert hq.next_id == before, "a rejected application must not be sent to the head office"


def test_step7_a_silent_head_office_is_502(web, api, monkeypatch):
    monkeypatch.setattr(api, "HEAD_OFFICE", "http://127.0.0.1:9", raising=False)   # nothing listens here
    try:
        r = call(web, "post", "/apply", 7, json=RAVI)
    except httpx.ConnectError:
        pytest.fail("With the head office switched off, /apply crashed. Catch httpx.ConnectError and "
                    "raise HTTPException(status_code=502, ...)")
    assert r.status_code == 502, f"with the head office switched off, /apply answered {r.status_code}; it should answer 502"
