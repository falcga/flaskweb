from db_session import global_init, create_session


def main():
    db_name = input().strip()
    global_init(db_name)
    session = create_session()
    from jobs import Jobs
    for job in session.query(Jobs).filter(
        Jobs.work_size < 20,
        Jobs.is_finished == 0
    ).all():
        print(job)


if __name__ == '__main__':
    main()
