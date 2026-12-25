# from schemas.users import User, Foydalanuvchi


# user = User(
#     name="Turdiali",
#     age=20,
#     is_active=True,
# )

# print(user)

# print(type(user)) # pydantic object ## <class 'schemas.users.User'>

# data = user.model_dump()

# print(type(data)) # dict (python dict object)

# json_data = user.model_dump_json()

# print(json_data) # json string object

# print(type(json_data)) # str (json string object)

# data = {
#     "name": "Turdiali",
#     "age": "20",
#     "is_active": True,
# }

# print(type(data))

### python dict to pydantic object

# user = User.model_validate(data)

# print(user)

# print(type(user)) # pydantic object

# snake_cace
# camelCase



# data = {
#     "firstName": "Turdiali",
#     "lastName": "Abdullayev",
# }

# user = Foydalanuvchi.model_validate(data)

# print(user.first_name)
# print(user.last_name)

# user = Foydalanuvchi(
#     first_name="Turdiali",
#     last_name="Abdullayev",
# )

# print(type(user))

# print(user.model_dump(by_alias=True)) # {'firstName': 'Turdiali', 'lastName': 'Abdullayev'}
