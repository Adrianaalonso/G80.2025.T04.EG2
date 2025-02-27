"""class for testing the regsiter_order method"""
import unittest
from freezegun import freeze_time

from uc3m_money import AccountManager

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

    def funcion_usar_accountmanager(self):
        """dummy function"""
        account_manager = AccountManager()
        account_manager.otra_funcion(1)


if __name__ == '__main__':
    unittest.main()
