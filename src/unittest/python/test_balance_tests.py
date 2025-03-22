"""Tests para el metodo 3"""

import unittest
import os
import json

from freezegun import freeze_time

from uc3m_money import AccountManager, AccountManagementException


# pylint disable=too-many-public-methods
class MyTransactionsTests(unittest.TestCase):
    """Test para el metodo 3"""

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_1(self):
        """Test 1 para el metodo que muestra el camino basico de pasar
        por el bucle una vez"""
        iban_number = "ES1321002904010252805001"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "10000.00")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_2(self):
        """Test 2 para el metodo 3 que demuestra que pasa si solo se ejecuta el bucle
        dos veces"""
        iban_number = "ES8658342044541216872704"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "-4374.91")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_3(self):
        """Test 2 para el metodo 3 que demuestra que pasa si se ejecuta el bucle
        n-1 veces siendo n = 4 en este caso"""
        iban_number = "ES3559005439021242088295"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "9268.29")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_4(self):
        """Test 2 para el metodo 3 que demuestra que pasa si se ejecuta el bucle
        n veces siendo n = 4 en este caso"""
        iban_number = "ES7156958200176924034556"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "-9335.05")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_5(self):
        """Test 2 para el metodo 3 que demuestra que pasa si se ejecuta el bucle
        n+1 veces siendo n = 4 en este caso"""
        iban_number = "ES6211110783482828975098"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "2947.55")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    @freeze_time("2025/03/25")
    def test_balance_valid_ok_6(self):
        """Test 6 para demostrar que no se sobreescribe en el fichero balance_store.json"""
        iban_number = "ES6211110783482828975098"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next(
            (item for item in balance_store if item["IBAN"] == iban_number), None
        )
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "2947.55")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

    def test_balance_not_valid_1(self):
        """Test 1 para comprobar el camino basico del metodo 3"""
        iban_number = 1123423
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(cm.exception.message, "Invalid IBAN, type != str")

    def test_balance_not_valid_2(self):
        """Test 2 para comprobar que da excepcion si no mide 24"""
        iban_number = "ES132100290401025280"
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

    def test_balance_not_valid_3(self):
        """Test 3 para comprobar que da excepcion si no empieza por ES"""
        iban_number = "ER1321002904010252805001"
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(cm.exception.message, "Invalid IBAN, not ES")

    def test_balance_not_valid_4(self):
        """Test 4 para comprobar que el IBAN da error si no es valido"""
        iban_number = "ES3112009204010252805001"
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(cm.exception.message, "Invalid IBAN")

    def test_balance_not_valid_5(self):
        """Test 5 para comprobar que el iban da excepcion si contiene mas letras"""
        iban_number = "ESEDC1007i275313ii489p78"
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(cm.exception.message, "Invalid IBAN")

    def test_balance_not_valid_6(self):
        """Test 5 para comprobar que el iban da excepcion si contiene mas letras"""
        iban_number = "ES7521007027531300489873"
        my_manager = AccountManager()

        with self.assertRaises(AccountManagementException) as cm:
            my_manager.calculate_balance(iban_number)
        self.assertEqual(
            cm.exception.message, "ERROR: IBAN no encontrado en transactions"
        )
