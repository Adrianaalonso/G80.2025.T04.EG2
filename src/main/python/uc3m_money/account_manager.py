"""Module"""

import json
import os.path

# import re
# from datetime import datetime, timezone
from json import JSONDecodeError
from uc3m_money.account_deposit import AccountDeposit
from uc3m_money.transfer_request import TransferRequest
from uc3m_money.account_management_exception import AccountManagementException


# todo: mirar si se pueden usar estos disable
# pylint: disable=too-many-locals
# pylint: disable=unused-argument
# pylint: disable=unspecified-encoding
# pylint: disable=unused-variable
class AccountManager:
    """Class for providing the methods for managing the orders"""

    def __init__(self):
        pass

    @staticmethod
    def validate_iban(iban: str):
        """Devuelve true si el iban es valido y false en caso contrario"""
        if not isinstance(iban, str):
            raise AccountManagementException("Invalid IBAN, type != str")
        if len(iban) != 24:
            raise AccountManagementException("Invalid IBAN, len != 24")
        if not iban.startswith("ES"):
            raise AccountManagementException("Invalid IBAN, not ES")
        nuevo_iban = iban[4:] + iban[:4]
        nuevo_iban_numerico = ""
        for num in nuevo_iban:
            if num.isdigit():
                nuevo_iban_numerico += num
            else:
                nuevo_iban_numerico += str(ord(num) - 55)
        return int(nuevo_iban_numerico) % 97 == 1

    @staticmethod
    def validate_concept(concept: str):
        if not isinstance(concept, str):
            raise AccountManagementException("Invalid concept, type != str")
        if len(concept) < 10:
            raise AccountManagementException("Invalid concept, len < 10")
        if len(concept) > 30:
            raise AccountManagementException("Invalid concept, len > 30")
        if " " not in concept:
            raise AccountManagementException("Invalid concept, no space")
        return True

    # pylint: disable=too-many-arguments
    def transfer_request(
        self,
        from_iban: str,
        to_iban: str,
        concept: str,
        transfer_type: str,
        date: str,
        amount: float,
    ):
        """Genera un transfer request y lo almacena en un fichero, en caso de ser correcto"""
        if not self.validate_iban(from_iban) and not isinstance(from_iban[2:], int):
            raise AccountManagementException("Invalid FROM IBAN, not numeric")
        if not self.validate_iban(to_iban) and not isinstance(to_iban[2:], int):
            raise AccountManagementException("Invalid TO IBAN, not numeric")
        if not self.validate_concept(concept) or any(
            char.isdigit() for char in concept
        ):
            raise AccountManagementException("Invalid concept, formato no valido")
        # Aqui tenemos que añadir todas las comprobaciones de los test
        my_transfer = TransferRequest(
            from_iban=from_iban,
            to_iban=to_iban,
            transfer_concept=concept,
            transfer_type=transfer_type,
            transfer_date=date,
            transfer_amount=amount,
        )
        json_files_store = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError:
            data_list = []
        except JSONDecodeError:
            raise AccountManagementException("JSON Decode Error")
        if my_transfer.to_json() not in data_list:
            data_list.append(my_transfer.to_json())
            with open(file_store, "w", encoding="UTF-8", newline="") as file:
                json.dump(data_list, file, indent=2)
        return my_transfer.transfer_code

    # todo escribir fichero con la transferencia

    def deposit_into_account(self, input_file: str) -> bool:
        "todavia no se ha implementado"
        print(input_file)
        try:
            with open(input_file, "r", encoding="UTF-8", newline="") as file:
                deposit_list = json.load(file)
        except FileNotFoundError:
            raise AccountManagementException("File not found")
        except JSONDecodeError:
            raise AccountManagementException(
                "JSON Decode Error"
            )  # pylint: disable=raise-missing-from
        print(deposit_list)
        try:
            iban = deposit_list["IBAN"]
            amount = deposit_list["AMOUNT"]
        except KeyError:
            raise AccountManagementException(" ERROR clave incorrecta")
        my_deposit = AccountDeposit(to_iban=iban, deposit_amount=amount)
        my_signature = my_deposit.deposit_signature

        json_files_store = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        deposit_store = json_files_store + "/transfer_store.json"
        try:
            with open(deposit_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError:
            data_list = []
        except JSONDecodeError:
            raise AccountManagementException("JSON Decode Error")
        data_list.append(my_deposit.to_json())
        # to do: comprobar que en la lista no esta mi deposito, si esta doy error
        with open(deposit_store, "w", encoding="UTF-8", newline="") as file:
            json.dump(data_list, file, indent=2)

        # hacer validar iban y validar el formato del amount
        return my_deposit.deposit_signature
