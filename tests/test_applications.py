test_application_json={
 "company":"Google",
        "role":"SWE",
        "location":"Remote",
        "status":"applied"
}
def test_create_application( test_application):
    # res = client.post('/applications',json=test_application_json)
    assert test_application["company"] == "Redi"
    assert test_application["role"] == "Engineer"
    assert test_application["id"] is not None

def test_get_all_application(client,test_application):
    res = client.get("/applications")
    assert res.status_code == 200 
    data = res.json() 
    assert isinstance(data,list) 
    assert len(data) >= 1

def test_update_application(client, test_application):
    app_id = test_application["id"]
    res = client.put(f"/applications/{app_id}", json={
        "company":"New Redi",
        "role":"Teacher",
        "location":"Munich",
        "status":"offered"
    })
    assert res.status_code == 200 
    data = res.json() 
    assert data["company"] == "New Redi"
    assert data["role"] == "Teacher"
    assert data["location"] == "Munich"
    assert data["status"] == "offered"

def test_delete_application(client, test_application):
    app_id = test_application["id"]
    res = client.delete(f"/applications/{app_id}")
    assert res.status_code == 200 



# def test_delete_application(client):
#     # create a record to be deleted 
#     create = client.post("/applications",json=test_application_json)
#     app_id = create.json()["id"]
#     # delete it
#     res = client.delete(f"/applications/{app_id}")
#     assert res.status_code == 200 


