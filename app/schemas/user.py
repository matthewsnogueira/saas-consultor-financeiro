from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict


class UserCreate(BaseModel):
    name: str = Field(min_length=1)
    email: EmailStr
    password: str

    @field_validator("name")
    @classmethod
    def validar_nome(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("O nome não pode estar vazio")

        return value

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr