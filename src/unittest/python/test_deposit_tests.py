# pylint: disable=too-many-public-methods
"""Tests for the deposit_into_account method"""

import unittest
import os

from freezegun import freeze_time

from uc3m_money import AccountManager, AccountManagementException


class MyDepositTests(unittest.TestCase):
    """Tests for the deposit_into_account method"""

    @freeze_time("25/03/2025")
    def test_valid_ok(self):
        """Test que corresponde al 1 en el Excel que comprueba todos los nodos
        terminales (5,35,36,37,20,38,39,40,41,13,42,43,45,28,45,46,47,48,49,50,9)"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_valid.json"
        my_manager = AccountManager()
        result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            result, "de2ad19a1e8b84e4c6e18a23f407095638e15f6b7452993a80e090f1ab3a66ff"
        )

    def test_1_borr(self):
        """Test 2 que comprueba el nodo 1 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_1.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_1_dupli(self):
        """Test 3 que comprueba el nodo 1 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_1.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_2_5_borr(self):
        """Test 4 que comprueba el nodo 2 y 5 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_2_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_2_5_dupli(self):
        """Test 5 que comprueba el nodo 2 y 5 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_2_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_5_modif(self):
        """Test 6 que comprueba el nodo 5 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_3_borr(self):
        """Test 7 que comprueba el nodo 3 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_3.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_3_dupli(self):
        """Test 8 que comprueba el nodo 3 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_3.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_4_9_borr(self):
        """Test 9 que comprueba el nodo 4 y 9 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_4_9.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_4_9_dupli(self):
        """Test 10 que comprueba el nodo 4 y 9 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_4_9.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_9_modif(self):
        """Test 11 que comprueba el nodo 9 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_9.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_6_borr(self):
        """Test 12 que comprueba el nodo 6 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_6.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_6_dupli(self):
        """Test 13 que comprueba el nodo 6 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_6.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_7_13_borr(self):
        """Test 14 que comprueba el nodo 7 y 13 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_7_13.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_7_13_dupli(self):
        """Test 15 que comprueba el nodo 7 y 13 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_7_13.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_13_modif(self):
        """Test 16 que comprueba el nodo 13 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_13.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_8_borr(self):
        """Test 17 que comprueba el nodo 8 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_8.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_8_dupli(self):
        """Test 18 que comprueba el nodo 8 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_8.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_10_borr(self):
        """Test 19 que comprueba el nodo 10 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_10.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_10_dupli(self):
        """Test 20 que comprueba el nodo 10 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_10.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_11_20_borr(self):
        """Test 21 que comprueba el nodo 11 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_11_20.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_11_20_dupli(self):
        """Test 22 que comprueba el nodo 11 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_11_20.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_20_modif(self):
        """Test 23 que comprueba el nodo 20 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_20.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_12_borr(self):
        """Test 24 que comprueba el nodo 12 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_12.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_12_dupli(self):
        """Test 25 que comprueba el nodo 12 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_12.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_14_borr(self):
        """Test 26 que comprueba el nodo 14 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_14.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_14_dupli(self):
        """Test 27 que comprueba el nodo 14 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_14.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_15_28_borr(self):
        """Test 28 que comprueba el nodo 15 y 28 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_15_28.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_15_28_dupli(self):
        """Test 29 que comprueba el nodo 15 y 28 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_15_28.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_28_modif(self):
        """Test 30 que comprueba el nodo 28 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_28.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_16_borr(self):
        """Test 31 que comprueba el nodo 16 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_16.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_16_dupli(self):
        """Test 32 que comprueba el nodo 16 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_16.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_17_35_borr(self):
        """Test 33 que comprueba el nodo 17 y 35 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_17_35.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_17_35_dupli(self):
        """Test 34 que comprueba el nodo 17 y 35 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_17_35.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_35_modif(self):
        """Test 35 que comprueba el nodo 35 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_35.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_18_36_borr(self):
        """Test 36 que comprueba el nodo 18 y 36 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_18_36.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_18_36_dupli(self):
        """Test 37 que comprueba el nodo 18 y 36 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_18_36.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_36_modif(self):
        """Test 38 que comprueba el nodo 36 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_36.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_19_37_borr(self):
        """Test 39 que comprueba el nodo 19 y 37 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_19_37.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_19_37_dupli(self):
        """Test 40 que comprueba el nodo 19 y 37 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_19_37.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_37_modif(self):
        """Test 41 que comprueba el nodo 37 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_37.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_21_38(self):
        """Test 42 que comprueba el nodo 21 y 38 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_21_38.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_21_38(self):
        """Test 43 que comprueba el nodo 21 y 38 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_21_38.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_38(self):
        """Test 44 que comprueba el nodo 38 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_38.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_22_39(self):
        """Test 45 que comprueba el nodo 22 y 39 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_22_39.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

    def test_dupli_22_39(self):
        """Test 46 que comprueba el nodo 22 y 39 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_22_39.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_39(self):
        """Test 47 que comprueba el nodo 39 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_39.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "Invalid IBAN, not ES")

    def test_borr_23_40(self):
        """Test 48 que comprueba el nodo 23 y 40 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_23_40.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

    def test_dupli_23_40(self):
        """Test 49 que comprueba el nodo 23 y 40 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_23_40.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "Invalid IBAN, len != 24")

    def test_modif_40(self):
        """Test 50 que comprueba el nodo 40 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_40.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Los datos del JSON no tiene los valores validos"
        )

    def test_borr_24_41(self):
        """Test 51 que comprueba el nodo 24 y 41 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_24_41.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_24_41(self):
        """Test 52 que comprueba el nodo 24 y 41 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_24_41.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_41(self):
        """Test 53 que comprueba el nodo 41 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_41.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_25_42(self):
        """Test 54 que comprueba el nodo 25 y 42 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_25_42.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_25_42(self):
        """Test 55 que comprueba el nodo 25 y 42 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_25_42.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_42(self):
        """Test 56 que comprueba el nodo 42 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_42.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_26_43(self):
        """Test 57 que comprueba el nodo 26 y 43 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_26_43.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_dupli_26_43(self):
        """Test 58 que comprueba el nodo 26 y 43 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_26_43.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_modif_43(self):
        """Test 59 que comprueba el nodo 43 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_43.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "El JSON no tiene la estructura esperada."
        )

    def test_borr_27_44(self):
        """Test 60 que comprueba el nodo 27 y 45 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_27_44.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_27_44(self):
        """Test 61 que comprueba el nodo 27 y 44 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_27_44.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_44(self):
        """Test 62 que comprueba el nodo 44 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_44.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_29_45(self):
        """Test 63 que comprueba el nodo 29 y 45 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_29_45.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_29_45(self):
        """Test 64 que comprueba el nodo 29 y 45 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_29_45.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_45(self):
        """Test 65 que comprueba el nodo 45 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_45.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_borr_30_46(self):
        """Test 66 que comprueba el nodo 30 y 46 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_30_46.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_dupli_30_46(self):
        """Test 67 que comprueba el nodo 30 y 46 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_30_46.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_modif_46(self):
        """Test 68 que comprueba el nodo 46 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_46.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_borr_31_47(self):
        """Test 69 que comprueba el nodo 31 y 47 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_31_47.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_dupli_31_47(self):
        """Test 70 que comprueba el nodo 31 y 47 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_31_47.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_modif_47(self):
        """Test 71 que comprueba el nodo 47 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_47.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_borr_32_48(self):
        """Test 72 que comprueba el nodo 32 y 48 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_32_48.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_dupli_32_48(self):
        """Test 73 que comprueba el nodo 32 y 48 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_32_48.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_modif_48(self):
        """Test 74 que comprueba el nodo 48 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_48.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_borr_33_49(self):
        """Test 75 que comprueba el nodo 33 y 49 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_33_49.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_dupli_33_49(self):
        """Test 76 que comprueba el nodo 33 y 49 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_33_49.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_modif_49(self):
        """Test 77 que comprueba el nodo 49 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_49.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            cm.exception.message, "Invalid amount, format should be 'EUR ####.##'"
        )

    def test_borr_34_50(self):
        """Test 78 que comprueba el nodo 34 y 50 borrado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_34_50.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_dupli_34_50(self):
        """Test 79 que comprueba el nodo 34 y 50 duplicado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_34_50.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_modif_50(self):
        """Test 80 que comprueba el nodo 50 modificado"""
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_50.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")


if __name__ == "__main__":
    unittest.main()
