"""Fichero para escribir los metodos"""

import json
import os.path

import re

from datetime import datetime, timezone
from json import JSONDecodeError
from uc3m_money.account_deposit import AccountDeposit
from uc3m_money.transfer_request import TransferRequest
from uc3m_money.account_management_exception import AccountManagementException


class AccountManager:
    """Clase que contiene los metodos"""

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
        """Funcion para validar el concepto"""
        if not isinstance(concept, str):
            raise AccountManagementException("Invalid concept, type != str")
        if len(concept) < 10:
            raise AccountManagementException("Invalid concept, len < 10")
        if len(concept) > 30:
            raise AccountManagementException("Invalid concept, len > 30")
        if " " not in concept:
            raise AccountManagementException("Invalid concept, no space")
        return True

    @staticmethod
    def validate_type(transfer_type: str):
        """Funcion para validar el tipo de transferencia"""
        if not isinstance(transfer_type, str):
            raise AccountManagementException("Invalid transfer type, type != str")
        if transfer_type not in ["ORDINARY", "INMEDIATE", "URGENT"]:
            raise AccountManagementException("Invalid transfer type, tipo no valido")
        return True

    @staticmethod
    def validate_date(transfer_date: str):
        """Funcion para validar la fecha"""
        if not isinstance(transfer_date, str):
            raise AccountManagementException("Invalid date, type != str")
        if (
            len(transfer_date) != 10
            or transfer_date[2] != "/"
            or transfer_date[5] != "/"
        ):
            raise AccountManagementException("Invalid date, formato no válido")
        dia = transfer_date[0:2]
        mes = transfer_date[3:5]
        anno = transfer_date[6:10]
        if not dia.isdigit() or not 1 <= int(dia) <= 31:
            raise AccountManagementException("Invalid date, dia no valido")
        if not mes.isdigit() or not 1 <= int(mes) <= 12:
            raise AccountManagementException("Invalid date, mes no valido")
        if not anno.isdigit() or not 2025 <= int(anno) <= 2050:
            raise AccountManagementException("Invalid date, año no valido")

        input_date = datetime.strptime(transfer_date, "%d/%m/%Y").date()
        if input_date > datetime.today().date():
            raise AccountManagementException("Invalid date, fecha posterior a hoy")

        return True

    @staticmethod
    def validate_amount(amount: float):
        """Funcion para validar el importe"""
        if not isinstance(amount, float):
            raise AccountManagementException("Invalid amount, type != float")

        if amount < 10.00 or amount > 10000.00:
            raise AccountManagementException("Invalid amount, no en rango")

        amount_str = f"{amount:.2f}"

        if float(amount_str) != amount:
            raise AccountManagementException("Invalid amount, no 2 decimales")

        return True

    @staticmethod
    def validate_amount_deposit(deposit_amount: str):
        """Funcion para validar el importe del deposito"""
        if not isinstance(deposit_amount, str):
            raise AccountManagementException("Invalid amount, type != str")
        if not re.match(r"^EUR \d{4}\.\d{2}$", deposit_amount):
            raise AccountManagementException(
                "Invalid amount, format should be 'EUR ####.##'"
            )
        return True

    # pylint: disable=too-many-arguments
    def transfer_request(
        self,
        from_iban: str,
        to_iban: str,
        concept: str,
        transfer_type: str,
        transfer_date: str,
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
        if not self.validate_type(transfer_type):
            raise AccountManagementException("Invalid transfer type, tipo no valido")
        if not self.validate_date(transfer_date):
            raise AccountManagementException("Invalid date, fecha no valida")
        if not self.validate_amount(amount):
            raise AccountManagementException("Invalid amount, amount no valida")

        # Aqui tenemos que añadir todas las comprobaciones de los test
        my_transfer = TransferRequest(
            from_iban=from_iban,
            to_iban=to_iban,
            transfer_concept=concept,
            transfer_type=transfer_type,
            transfer_date=transfer_date,
            transfer_amount=amount,
        )
        json_files_store = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        try:
            with open(file_store, "r", encoding="utf-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError:
            data_list = []
        except JSONDecodeError as exc:
            raise AccountManagementException("JSON Decode Error") from exc
        if my_transfer.to_json() not in data_list:
            data_list.append(my_transfer.to_json())
            with open(file_store, "w", encoding="UTF-8", newline="") as file:
                json.dump(data_list, file, indent=2)
        return my_transfer.transfer_code

    def deposit_into_account(self, input_file: str) -> bool:
        """Metodo 2, deposita una cantidad en una cuenta y lo almacena en un fichero"""
        try:
            with open(input_file, "r", encoding="UTF-8", newline="") as file:
                deposit_list = json.load(file)
        except FileNotFoundError as exc:
            raise AccountManagementException("File not found") from exc
        except JSONDecodeError as exc:
            raise AccountManagementException("JSON Decode Error") from exc

        try:
            iban = deposit_list["IBAN"]
            amount = deposit_list["AMOUNT"]

        except KeyError as exc:
            raise AccountManagementException(
                "El JSON no tiene la estructura esperada."
            ) from exc

        if not self.validate_iban(iban):
            raise AccountManagementException(
                "Los datos del JSON no tiene los valores validos"
            )
        if not self.validate_amount_deposit(amount):
            raise AccountManagementException(
                "Los datos del JSON no tiene los valores validos"
            )

        my_deposit = AccountDeposit(to_iban=iban, deposit_amount=amount)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        deposit_store = json_files_store + "/deposit_store.json"
        try:
            with open(deposit_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError:
            data_list = []
        except JSONDecodeError as exc:
            raise AccountManagementException("JSON Decode Error") from exc

        if my_deposit.to_json() not in data_list:
            data_list.append(my_deposit.to_json())
            with open(deposit_store, "w", encoding="UTF-8", newline="") as file:
                json.dump(data_list, file, indent=2)

        return my_deposit.deposit_signature

    def calculate_balance(self, iban_number: str) -> bool:
        """Metodo 3, calcula el balance de una misma cuenta y lo almacena en un fichero"""
        if not self.validate_iban(iban_number):
            raise AccountManagementException("Invalid IBAN")

        json_files_store = os.path.join(os.path.dirname(__file__), "../../../JsonFiles")
        transactions_file = os.path.join(json_files_store, "transactions.json")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        try:
            with open(transactions_file, "r", encoding="utf-8", newline="") as file:
                transactions = json.load(file)
        except FileNotFoundError as exc:
            raise AccountManagementException(
                "ERROR: no se encuentra el fichero transactions.json"
            ) from exc
        except JSONDecodeError as exc:
            raise AccountManagementException(
                "ERROR: JSON Decode Error en transactions.json"
            ) from exc

        balance = 0.0
        found = False

        for transaction in transactions:
            if transaction["IBAN"] == iban_number:
                found = True
                amount = float(transaction["amount"])
                balance += amount

        if not found:
            raise AccountManagementException(
                "ERROR: IBAN no encontrado en transactions"
            )

        balance_data = {
            "IBAN": iban_number,
            "balance": f"{balance:.2f}",
            "timestamp": datetime.now(timezone.utc).strftime("%d/%m/%Y"),
        }

        try:
            with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
                balance_store = json.load(file)
        except FileNotFoundError:
            balance_store = []
        except JSONDecodeError as exc:
            raise AccountManagementException(
                "ERROR: JSON Decode Error en balance_store.json"
            ) from exc

        if balance_data not in balance_store:
            balance_store.append(balance_data)

        try:
            with open(balance_store_file, "w", encoding="utf-8", newline="") as file:
                json.dump(balance_store, file, indent=2)
        except Exception as e:
            raise AccountManagementException(
                f"ERROR: No es posible escribir en el balance_store.json: {str(e)}"
            ) from e

        return True
