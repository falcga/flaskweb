from db_session import global_init, create_session


def main():
    db_name = input().strip()
    global_init(db_name)
    session = create_session()
    from users import User
    for user in session.query(User).filter(
        (User.position.contains('chief')) | (User.position.contains('middle'))
    ).all():
        print(user)


if __name__ == '__main__':
    main()
