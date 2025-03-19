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
        concept = "Texto valido"  # concepto valido de 10 caracteres
        transfer_type = "URGENT"  # tipo de transferencia valido
        date = "1/1/2025"  # fecha valida que comprueba los valores limite
        amount = 10.00  # cantidad valida que comprueba los valores limite
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "1f9d2f43ad3a191b071b5726a39cb981")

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
        concept = "Texto valido"  # concepto valido de 11 caracteres
        transfer_type = "ORDINARY"
        date = "2/2/2026"
        amount = 10.01
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "643467e429cc27814436a0c8c06960ed")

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
        concept = "tipo valido de vn caracteress"
        transfer_type = "INMEDIATE"
        date = "30/11/2049"
        amount = 10000.00
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "7e6ee21bb18214e64429861b7bef4ebc")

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
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = "31/12/2050"
        amount = 9999.99
        my_manager = AccountManager()
        result = my_manager.transfer_request(
            from_iban, to_iban, concept, transfer_type, date, amount
        )
        self.assertEqual(result, "8ecb23f5b516712c5e8238c70d68a3f7")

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

    def test1_transfer_not_valid_from_iban(self, haslib=None):
        """Comprueba el TC7 que comprueba que el from_iban sea de tipo str"""
        from_iban = 58439825
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, type != str")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test2_transfer_not_valid_from_iban(self, haslib=None):
        """Corresponde con el TC8 que comprueba que el iban sea de 23 caracteres"""
        from_iban = "ES752100702753130048987"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test3_transfer_not_valid_from_iban(self, haslib=None):
        """Corresponde con el TC9 que comprueba que el iban sea de 25 caracteres"""
        from_iban = "ES75210070275313004898789"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test4_transfer_not_valid_from_iban(self, haslib=None):
        """Corresponde con el TC7 que comprueba que el iban empiece por ES"""
        from_iban = "DE7521007027531300489878"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, not ES")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test5_transfer_not_valid_from_iban(self, haslib=None):
        """Corresponde con el TC8 que comprueba que el iban[2:] sea numérico"""
        from_iban = "ESEDC1007i275313ii489p78"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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

    def test6_transfer_not_valid_to_iban(self, haslib=None):
        """Comprueba el TC10 que comprueba que el from_iban sea de tipo str"""
        from_iban = "ES1321002904010252805001"
        to_iban = 58439825
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, type != str")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test7_transfer_not_valid_to_iban(self, haslib=None):
        """Corresponde con el TC11 que comprueba que el iban sea de 23 caracteres"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES752100702753130048987"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test8_transfer_not_valid_to_iban(self, haslib=None):
        """Corresponde con el TC14 que comprueba que el iban sea de 25 caracteres"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES75210070275313004898789"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test9_transfer_not_valid_to_iban(self, haslib=None):
        """Corresponde con el TC12 que comprueba que el iban empiece por ES"""
        from_iban = "ES1321002904010252805001"
        to_iban = "SW1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid IBAN, not ES")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test10_transfer_not_valid_to_iban(self, haslib=None):
        """Corresponde con el TC13 que comprueba que el iban[2:] sea numérico"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ESEDC1007i275313ii489p78"
        concept = "tipo valido de tt caracteresss"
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
        self.assertEqual(cm.exception.message, "Invalid TO IBAN, not numeric")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test11_transfer_not_valid_concept(self, haslib=None):
        """Corresponde con el TC15 que comprueba que el concepto sea de tipo str"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = 58439825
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
        self.assertEqual(cm.exception.message, "Invalid concept, type != str")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test12_transfer_not_valid_concept(self, haslib=None):
        """Corresponde con el TC16 que comprueba que el concepto mida 10 o mas caracteres"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "No valido"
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
        self.assertEqual(cm.exception.message, "Invalid concept, len < 10")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test13_transfer_not_valid_concept(self, haslib=None):
        """Corresponde con el TC17 que comprueba que el concepto mida 30 o menos caracteres"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "No valido de tt caracteressssss"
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
        self.assertEqual(cm.exception.message, "Invalid concept, len > 30")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test14_transfer_not_valid_concept(self, haslib=None):
        """Corresponde con el TC18 que comprueba que el concepto tenga un formato valido"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "Conceptosinespacios"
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
        self.assertEqual(cm.exception.message, "Invalid concept, no space")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test15_transfer_not_valid_concept(self, haslib=None):
        """Corresponde con el TC18 que comprueba que el concepto tenga un formato valido"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "Concepto con 284582735"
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
        self.assertEqual(cm.exception.message, "Invalid concept, formato no valido")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)


    def test16_transfer_not_valid_type(self, haslib=None):
        """corresponde con el TC19 que comprueba que el tipo de transferencia sea valido"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = 3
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
        self.assertEqual(cm.exception.message, "Invalid transfer type, tipo no valido")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test17_transfer_not_valid_type(self, haslib=None):
        """corresponde con el TC20 que comprueba que el tipo de transferencia sea valido"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "OTRO"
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
        self.assertEqual(cm.exception.message, "Invalid transfer type, tipo no valido")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test18_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC21 que comprueba que la fecha sea de tipo str"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 7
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test19_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC22 que comprueba que el dia no sea válido (con tres cifras)"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 000/12/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test20_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC23 que comprueba que el dia no sea válido (con una cifra)"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 0/12/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test21_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC24 que comprueba que el dia no sea válido (con dos cifras pero tiene que ser > 0)"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 00/12/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test22_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC25 que comprueba que el mes no sea válido tiene que ser el segundo caracter > 0"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 12/00/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test23_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC26 que comprueba que el dia no sea válido es > 31"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 32/12/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

    def test24_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC27 que comprueba que el mes no sea válido es > 12"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 12/13/2025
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

    def test25_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC28 que comprueba que el año no sea válido es < 2025"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 12/12/2024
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)


    def test26_transfer_not_valid_date(self, haslib=None):
        """corresponde con el TC29 que comprueba que el año no sea válido es > 2050"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 12/12/2051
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

    """def test27_transfer_not_valid_date(self, haslib=None):
        
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 12/12/2051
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
        self.assertEqual(cm.exception.message, "Invalid date, fecha no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)"""

    def test28_transfer_not_valid_amount(self, haslib=None):
        """corresponde con el TC31 que comprueba que el amount sea float"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 1/1/2025
        amount = "texto"
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid amount, type != float")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

    def test29_transfer_not_valid_amount(self, haslib=None):
        """corresponde con el TC32 que comprueba que el amount sea > 10.00"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 1/1/2025
        amount = 9.99
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid amount, amount no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

    def test30_transfer_not_valid_amount(self, haslib=None):
        """corresponde con el TC33 que comprueba que el amount sea > 10000.00"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 1/1/2025
        amount = 10000.01
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid amount, amount no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

    def test31_transfer_not_valid_amount(self, haslib=None):
        """corresponde con el TC34 que comprueba que el amount tenga mas de dos decimales"""
        from_iban = "ES1321002904010252805001"
        to_iban = "ES1321002904010252805001"
        concept = "tipo valido de tt caracteresss"
        transfer_type = "ORDINARY"
        date = 1/1/2025
        amount = 10.0
        my_manager = AccountManager()

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = json_files_store + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original = hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(
                from_iban, to_iban, concept, transfer_type, date, amount
            )
        self.assertEqual(cm.exception.message, "Invalid amount, amount no valida")

        with open(file_store, "r", newline="") as file_final:
            hash_final = hashlib.md5(str(file_final).encode()).hexdigest()
        self.assertEqual(hash_original, hash_final)

if __name__ == "__main__":
    unittest.main()
