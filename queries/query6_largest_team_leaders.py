from db_session import global_init, create_session


def main():
    db_name = input().strip()
    global_init(db_name)
    session = create_session()
    from jobs import Jobs
    from users import User
    from sqlalchemy import func

    max_size = session.query(func.max(
        func.length(Jobs.collaborators) - func.length(
            func.replace(Jobs.collaborators, ',', '')
        ) + 1
    )).scalar()

    all_jobs = session.query(Jobs).all()
    leaders = set()
    for job in all_jobs:
        team_size = len(job.collaborators.split(', '))
        if team_size == max_size:
            leaders.add(job.team_leader)

    for user in session.query(User).filter(User.id.in_(leaders)).all():
        print(f'{user.surname} {user.name}')


if __name__ == '__main__':
    main()
