import unittest
import os

from freezegun import freeze_time

from uc3m_money import account_manager, AccountManager, AccountManagementException


@freeze_time("25/03/2025")
class MyDeposit_tests(unittest.TestCase):

    def test_valid_ok(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_valid.json"
        my_manager = AccountManager()
        result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(
            result, "de2ad19a1e8b84e4c6e18a23f407095638e15f6b7452993a80e090f1ab3a66ff"
        )

    def test_not_valid_ok_1_borr(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_1.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_not_valid_ok_1_dupli(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_1.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_not_valid_ok_2_5_borr(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_2_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_not_valid_ok_2_5_dupli(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_2_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")
        # to do: comprobar que almacén no se ha modificado, o si no existe, no se ha creado

    def test_not_valid_ok_5_modif(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_modif_5.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")
        # to do: comprobar que almacén no se ha modificado, o si no existe, no se ha creado


if __name__ == "__main__":
    unittest.main()
