"""class for testing the regsiter_order method"""

import hashlib
import unittest
import os
import json

# from logging import exception
# from sys import hash_info

from freezegun import freeze_time

from uc3m_money import AccountManager, AccountManagementException


# pylint: disable=too-many-locals
# pylint: disable=unused-argument
# pylint: disable=unspecified-encoding
# pylint: disable=unused-variable
class MyTestTransfer(unittest.TestCase):
    """class for testing the register_order method"""

    @freeze_time("25/03/2025")
    def test1_transfer_valid_ok(self):
        """test caso valido TC1 que comprueba los valores limite"""
        from_iban = "ES7521007027531300489873"
        to_iban = "ES1321002904010252805001"
        concept = "tipovalido"  # concepto valido de 10 caracteres
        transfer_type = "URGENT"  # tipo de transferencia valido
        date = "1/1/2025"  # fecha valida que comprueba los valores limite
        amount = 10.00  # cantidad valida que comprueba los valores limite
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "2ed569e1e1554f3f0c0da08a0b26814f")

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        found = False
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            self.fail("fichero no existe ???? porque ??")
        for item in data_list:
            if item["transfer_code"] == result:
                found = True
        self.assertTrue(found)

    @freeze_time("25/03/2025")
    def test2_transfer_valid_ok(self):
        """test caso valido TC2 cambian concepto, type, date y amount"""
        from_iban = "ES7521007027531300489873"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido"  # concepto valido de 11 caracteres
        transfer_type = "ORDINARY"
        date = "2/2/2026"
        amount = 10.01
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "7e306845e8210c23c06fa6ddba85ad13")

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        found = False
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            self.fail("fichero no existe ???? porque ??")
        for item in data_list:
            if item["transfer_code"] == result:
                found = True
        self.assertTrue(found)

    @freeze_time("25/03/2025")
    def test3_transfer_valid_ok(self):
        """test caso valido TC3 cambian concepto, type, date y amount"""
        from_iban = "ES7521007027531300489873"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 29 caracteress"
        transfer_type = "INMEDIATE"
        date = "30/11/2049"
        amount = 10000.00
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "a364f5e378d5b939d74620bd97822f8d")

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        found = False
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            self.fail("fichero no existe ???? porque ??")
        for item in data_list:
            if item["transfer_code"] == result:
                found = True
        self.assertTrue(found)

    @freeze_time("25/03/2025")
    def test4_transfer_valid_ok(self):
        """test caso valido TC4 cambian concepto, date y amount"""
        from_iban = "ES7521007027531300489873"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "f1bf7a1efa54749ba0606741ba668202")

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        file_store = json_files_store + "/transfer_store.json"
        found = False
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            self.fail("fichero no existe ???? porque ??")
        for item in data_list:
            if item["transfer_code"] == result:
                found = True
        self.assertTrue(found)

    def test1_transfer_not_valid_1(self, haslib=None):
        """Comprueba el TC7 que comprueba que el from_iban sea de tipo str"""
        from_iban = 58439825
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()
        # me creo un hash del fichero almacen

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN, type != str")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test2_transfer_not_valid_2(self, haslib=None):
        """Corresponde con el TC8 que comprueba que el iban sea de 23 caracteres"""
        from_iban = "ES752100702753130048987"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test3_transfer_not_valid_2(self, haslib=None):
        """Corresponde con el TC9 que comprueba que el iban sea de 25 caracteres"""
        from_iban = "ES75210070275313004898789"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test4_transfer_not_valid_2(self, haslib=None):
        """Corresponde con el TC7 que comprueba que el iban empiece por ES"""
        from_iban = "DE7521007027531300489878"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN, not ES")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test5_transfer_not_valid_2(self, haslib=None):
        """Corresponde con el TC8 que comprueba que el iban[2:] sea numérico"""
        from_iban = "ESEDC1007i275313ii489p78"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de 30 caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN, not numeric")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)


if __name__ == "__main__":
    unittest.main()
