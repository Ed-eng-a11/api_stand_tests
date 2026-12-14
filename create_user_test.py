import data
import sender_stand_request


# Return a copy of the user body with "firstName" set to the given value
def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body


# Positive checks: status 201, non-empty authToken, and exactly one matching row in the users table
def positive_assert(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)

    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""

    users_table_response = sender_stand_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]
    assert users_table_response.text.count(str_user) == 1


# Test 1. "firstName" has 2 characters (minimum allowed)
def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert("Aa")


# Test 2. "firstName" has 15 characters (maximum allowed)
def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert("Aaaaaaaaaaaaaaa")


# Negative checks for an invalid name: status 400 and the API's error message
# (the server returns its messages in Spanish)
def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name)
    response = sender_stand_request.post_new_user(user_body)

    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert (response.json()["message"] == "Has introducido un nombre de usuario no válido. "
                                          "El nombre solo puede contener letras del alfabeto latino, "
                                          "la longitud debe ser de 2 a 15 caracteres.")


# Negative checks for a missing or empty "firstName": status 400 and the API's error message
def negative_assert_no_firstname(user_body):
    response = sender_stand_request.post_new_user(user_body)

    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "No se han aprobado todos los parámetros requeridos"


# Test 3. "firstName" has 1 character (below minimum)
def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert_symbol("A")


# Test 4. "firstName" has 16 characters (above maximum)
def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert_symbol("Aaaaaaaaaaaaaaaa")


# Test 5. "firstName" contains a space
def test_create_user_has_space_in_first_name_get_error_response():
    negative_assert_symbol("A Aaa")


# Test 6. "firstName" contains special characters
def test_create_user_has_special_symbol_in_first_name_get_error_response():
    negative_assert_symbol("\"№%@\",")


# Test 7. "firstName" contains digits
def test_create_user_has_number_in_first_name_get_error_response():
    negative_assert_symbol("123")


# Test 8. The request has no "firstName" parameter
def test_create_user_no_first_name_get_error_response():
    user_body = data.user_body.copy()
    user_body.pop("firstName")
    negative_assert_no_firstname(user_body)


# Test 9. "firstName" is an empty string
def test_create_user_empty_first_name_get_error_response():
    user_body = get_user_body("")
    negative_assert_no_firstname(user_body)


# Test 10. "firstName" is a number instead of a string
def test_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body(12)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
