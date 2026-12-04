def userProfile(name: str, age: int, salary: float, email: str) -> dict[str, int]:
    return {
        "name": name,
        "age": age,
        "salary": salary,
        "email": email
    }


us = userProfile(
    'jatin',
    44,
    230.0,
    'jatin@kellton.com'
)

print(us)