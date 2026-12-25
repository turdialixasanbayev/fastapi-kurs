from pydantic import BaseModel, Field, ConfigDict


class User(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, lt=120)
    is_active: bool = True

    # gt = grater than
    # lt = less than
    # ge = greater than or equal to
    # le = less than or equal to
    # ... = required field
    # default = default value
    # pattern = regex pattern

    # def _email_pattern(self):
    #     return r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"


class Foydalanuvchi(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    first_name: str = Field(alias="firstName")
    last_name: str = Field(alias="lastName")
