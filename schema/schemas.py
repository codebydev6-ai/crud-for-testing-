def individual_serial(test) -> dict:
    return{
        "id": str(test["_id"]),
        "name": test.get("name"),
        "email" : test.get("email"),
        "address": test.get("address"),
        "phone_number": test.get("phone_number"),
        "password": test.get("password"),
        "complete": test.get("complete"),
        "image" : test.get("image"),
        "pdf": test.get("pdf"),
        "document": test.get("document")
    }


def list_serial(testes) -> list:
    return[individual_serial(test) for test in testes]