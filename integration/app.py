import sys
from pathlib import Path

CATALOG_PATH = (Path(__file__).resolve().parent.parent/ "modules"/ "user-registration")
sys.path.insert(0, str(CATALOG_PATH))
from registration import ConsoleSmsGateway, RegistrationError, RegistrationService


def handle_registration(service):
    phone = input('Номер телефона (+79991234567): ').strip()
    try:
        service.request_code(phone)
        code = input('Код из SMS: ').strip()
        session = service.confirm(phone, code)
        print(f'Пользователь зарегистрирован, ID: {session.user.id}')
        return session
    except RegistrationError as exc:
        print(f'Ошибка регистрации: {exc}')
        return None


def main():
    service = RegistrationService(ConsoleSmsGateway())
    session = None
    while True:
        print('\nГлавное меню\n1. Регистрация\n0. Выход')
        choice = input('Выберите действие: ').strip()
        if choice == '0':
            break
        if choice == '1':
            new_session = handle_registration(service)
            if new_session is not None:
                session = new_session
        else:
            print('Неизвестный пункт меню')


if __name__ == '__main__':
    main()
