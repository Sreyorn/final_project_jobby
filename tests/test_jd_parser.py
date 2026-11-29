from app.services.jd_parser import parse_jd_sub

# unit testings 
# AI usage: choosing the right library and explaining some concepts for the testings
def test_parse_jd_returns_dict(monkeypatch):
    class FakeResult:
        stdout = '{"company":"Redi", "role":"Student"} '
    monkeypatch.setattr("app.services.jd_parser.subprocess.run", lambda *args, **kwargs: FakeResult())
    result = parse_jd_sub("This is a testing job description. working in Berlin with Redi School as a student supervisor. you need to know basic computer skills, good english and some german")
    assert isinstance(result,dict)
    assert result["company"] == "Redi"


def test_parse_jd_strips_md(monkeypatch):
    class FakeResult:
        stdout = '```json\n{"company":"Redi", "role": "Student"}\n```'
    monkeypatch.setattr("app.services.jd_parser.subprocess.run", lambda *args, **kwargs: FakeResult())
    result = parse_jd_sub("This is a testing job description. working in Berlin with ReDi School as a student supervisor. you need to know basic computer skills, good english and some german")
    assert result["company"] == "Redi"