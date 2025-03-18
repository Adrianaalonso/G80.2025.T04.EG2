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
            result, "0f75c0a9652e01ff38584872f11d2ef911eafbac2334b7fba119e2c38bacb234"
        )

    def test_not_valid_ok_1_borr(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_1.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_not_valid_ok_2_borr(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_borr_2.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")

    def test_not_valid_ok_2_dupli(self):
        json_files_rf2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test = json_files_rf2 + "test_dupli_2.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")
        # to do: comprobar que almacén no se ha modificado, o si no existe, no se ha creado


if __name__ == "__main__":
    unittest.main()
