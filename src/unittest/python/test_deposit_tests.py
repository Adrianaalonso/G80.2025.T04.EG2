import unittest
import os

from freezegun import freeze_time

from uc3m_money import account_manager, AccountManager, AccountManagementException


@freeze_time("24/04/2015")
class MyDeposit_tests(unittest.TestCase):
    def test_valid_ok(self):
        JSON_FILES_RF2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test= JSON_FILES_RF2 + "test_valid.json"
        my_manager = AccountManager()
        result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(result, "7f7f327017d15ad67357c435d5bdef3efddca7cb2502860c8f4fd276a6c5434c")
        #to do: comprobar que el sichero deposit_store tiene ese deposit

    def test_not_valid_ok(self):
        JSON_FILES_RF2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test= JSON_FILES_RF2 + "test_borr_2.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")
        # to do: comprobar que almacén no se ha modificado, o si no existe, no se ha creado

    def test_not_valid_ok_2(self):
        JSON_FILES_RF2 = os.path.join(os.path.dirname(__file__), "../../JsonFiles/RF2/")
        file_to_test= JSON_FILES_RF2 + "test_dupli_2.json"

        my_manager = AccountManager()
        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.deposit_into_account(file_to_test)
        self.assertEqual(cm.exception.message, "JSON Decode Error")
        # to do: comprobar que almacén no se ha modificado, o si no existe, no se ha creado


if __name__ == "__main__":
    unittest.main()