from faker import Faker

fake: Faker = Faker()
user_name: str = fake.user_name()
password: str = fake.password()
