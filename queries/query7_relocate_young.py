"""
Запрос 7 — переселить всех младше 21 года из module_1 в module_3.
Вывод: изменённые колонисты.
"""
from db_session import global_init, create_session


def main():
    db_name = input().strip()
    global_init(db_name)
    session = create_session()
    from users import User
    affected = session.query(User).filter(
        User.address == 'module_1',
        User.age < 21
    ).all()
    for user in affected:
        user.address = 'module_3'
    session.commit()
    for user in affected:
        print(user)


if __name__ == '__main__':
    main()