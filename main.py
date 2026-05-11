from datetime import datetime
from db_session import global_init


def main():
    session = global_init('mars_explorer.db')
    from users import User
    captain = User(
        surname='Scott', name='Ridley', age=21,
        position='captain', speciality='research engineer',
        address='module_1', email='scott_chief@mars.org',
        hashed_password='cap', modified_date=datetime.now()
    )
    session.add(captain)
    session.commit()

    colonists = [
        User(surname='Weir', name='Andy', age=23, position='chief scientist',
             speciality='geologist', address='module_1',
             email='weir_andy@mars.org', hashed_password='weir123',
             modified_date=datetime.now()),
        User(surname='Watny', name='Mark', age=25, position='middle scientist',
             speciality='biologist', address='module_2',
             email='watny_mark@mars.org', hashed_password='mark123',
             modified_date=datetime.now()),
        User(surname='Kapoor', name='Venkat', age=15, position='intern',
             speciality='engineer', address='module_1',
             email='kapoor@mars.org', hashed_password='kap123',
             modified_date=datetime.now()),
        User(surname='Sanders', name='Teddy', age=28, position='director',
             speciality='manager', address='module_2',
             email='sanders@mars.org', hashed_password='teddy123',
             modified_date=datetime.now()),
        User(surname='Bean', name='Sean', age=17, position='chief engineer',
             speciality='engineer', address='module_1',
             email='bean@mars.org', hashed_password='bean123',
             modified_date=datetime.now()),
    ]
    for c in colonists:
        session.add(c)
    session.commit()

    from jobs import Jobs
    job = Jobs(
        team_leader=1, job='deployment of residential modules 1 and 2',
        work_size=15, collaborators='2, 3',
        start_date=datetime.now(), is_finished=False
    )
    session.add(job)
    session.commit()

    print("Database initialized successfully.")


if __name__ == '__main__':
    main()