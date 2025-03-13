"""class for testing the regsiter_order method"""
import hashlib
import unittest
import os
import json

from logging import exception
from sys import hash_info

from freezegun import freeze_time

from uc3m_money import AccountManager, AccountManagementException


class MyTestTransfer(unittest.TestCase):
    """class for testing the register_order method"""
    @freeze_time('22/03/2025')
    def test1_transfer_valid_ok( self ):
        """dummy test"""
        from_iban= "ES7521007027531300489873"
        to_iban = "iban valido"
        concept = "tipo valido de prueba"
        type = "URGENT"
        date= "14/12/2026"
        amount = 200.90
        my_manager = AccountManager()
        result = my_manager.transfer_request( from_iban, to_iban, concept, type, date, amount)
        self.assertEqual(result, "3b055cb4239fb671e143db3cbc56709a")

        JSON_FILES_STORE = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        file_store = JSON_FILES_STORE + "/transfer_store.json"
        found= False
        try:
            with open(file_store, "r", encoding="UTF-8", newline="") as file:
                data_list = json.load(file)
        except FileNotFoundError as ex:
            self.fail("fichero no existe ???? porque ??")
        for item in data_list:
            if item["transfer_code"]==result:
                found = True
        self.assertTrue(found)

    def test1_transfer_not_valid_1(self, haslib=None):
        #borro el transfer_store.json y compruebo que no se crea de nuevo si ejecuto este test
        from_iban = "DE7521007027531300489873"
        to_iban = "iban valido"
        concept = "tipo valido de prueba"
        type = "URGENT"
        date = "14/12/2026"
        amount = 200.90
        my_manager = AccountManager()
        #me creo un hash del fichero almacen

        JSON_FILES_STORE = os.path.join(os.path.dirname(__file__), "../../JsonFiles/")
        file_store = JSON_FILES_STORE + "/transfer_store.json"

        with open(file_store, "r", newline="") as file_org:
            hash_original= hashlib.md5(str(file_org).encode()).hexdigest()

        with self.assertRaises(AccountManagementException) as cm:
            result = my_manager.transfer_request(from_iban, to_iban, concept, type, date, amount)
        self.assertEqual(cm.exception.message, "Invalid FROM IBAN")



        with open(file_store, "r", newline="") as file_final:
            hash_final= hashlib.md5(str(file_final).encode()).hexdigest()

        self.assertEqual(hash_original, hash_final)

        #todo comprobar que el fichero refleja

    def funcion_usar_accountmanager(self):
        """dummy function"""
        account_manager = AccountManager()
        account_manager.otra_funcion(1)


if __name__ == '__main__':
    unittest.main()
