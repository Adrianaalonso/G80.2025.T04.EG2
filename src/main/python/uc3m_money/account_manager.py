"""Module """
import json
import os.path
import re
from datetime import datetime, timezone
from json import JSONDecodeError
from .account_deposit import AccountDeposit
from .transfer_request import TransferRequest
from .account_management_exception import AccountManagementException


class AccountManager:
    """Class for providing the methods for managing the orders"""
    def __init__(self):
        pass

    @staticmethod
    def validate_iban(iban: str):
        """RETURNs TRUE IF THE IBAN RECEIVED IS VALID SPANISH IBAN,
        OR FALSE IN OTHER CASE"""
        if len(iban) != 24 and not iban.startswith("ES"):
            return False
        nuevo_iban = iban[4:] + iban[:4]
        nuevo_iban_numerico = ""
        for num in nuevo_iban:
            if num.isdigit():
                nuevo_iban_numerico += num
            else:
                nuevo_iban_numerico += str(ord(num) - 55)
        return int(nuevo_iban_numerico) % 97 == 1

    def transfer_request(self, from_iban:str, to_iban:str, concept:str, type:str, date:str, amount:float):
        """dummy function"""
        if not self.validate_iban(from_iban):
            raise AccountManagementException("Invalid FROM IBAN")
        my_transfer = TransferRequest(from_iban=from_iban, to_iban=to_iban, transfer_concept=concept, transfer_type=type, transfer_date=date, transfer_amount=amount)

        JSON_FILES_STORE = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        file_store= JSON_FILES_STORE + "/transfer_store.json"
        try:
            with open(file_store,"r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            data_list = []
        except JSONDecodeError as ex:
            raise AccountManagementException("JSON Decode Error")


        data_list.append(my_transfer.to_json())
        with open(file_store, "w", encoding="UTF-8", newline="") as file:
            json.dump(data_list, file, indent=2)
        return my_transfer.transfer_code
    #todo escribir fichero con la transferencia

    def deposit_into_account(self, input_file:str)->bool:
        print(input_file)
        try:
            with open(input_file, "r", encoding="UTF-8", newline="") as file:
                deposit_list = json.load(file)
        except FileNotFoundError as ex:
            raise AccountManagementException("File not found")
        except JSONDecodeError as ex:
            raise AccountManagementException("JSON Decode Error")
        print(deposit_list)
        try:
            iban = deposit_list["IBAN"]
            amount = deposit_list["AMOUNT"]
        except KeyError as ex:
            raise AccountManagementException(" ERROR clave incorrecta")
        my_deposit = AccountDeposit(to_iban=iban, deposit_amount=amount)
        my_signature = my_deposit.deposit_signature

        JSON_FILES_STORE = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        deposit_store = JSON_FILES_STORE + "/transfer_store.json"
        try:
            with open(deposit_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            data_list = []
        except JSONDecodeError as ex:
            raise AccountManagementException("JSON Decode Error")
        data_list.append(my_deposit.to_json())
        #to do: comprobar que en la lista no esta mi deposito, si esta doy error
        with open(deposit_store, "w", encoding="UTF-8", newline="") as file:
            json.dump(data_list, file, indent=2)

        # hacer validar iban y validar el formato del amount
        return my_deposit.deposit_signature




