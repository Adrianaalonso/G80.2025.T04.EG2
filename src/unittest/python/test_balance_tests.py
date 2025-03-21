import unittest
import os
import json

from freezegun import freeze_time

from uc3m_money import AccountManager, AccountManagementException


# pylint disable=too-many-public-methods
class myTransactionsTests(unittest.TestCase):

    @freeze_time("2025/03/25")
    def test_balance_valid_ok(self):
        iban_number = "ES8658342044541216872704"

        my_manager = AccountManager()
        result = my_manager.calculate_balance(iban_number)
        self.assertEqual(result, True)

        json_files_store = os.path.join(os.path.dirname(__file__), "../../JsonFiles")
        balance_store_file = os.path.join(json_files_store, "balance_store.json")

        with open(balance_store_file, "r", encoding="utf-8", newline="") as file:
            balance_store = json.load(file)

        balance_data = next((item for item in balance_store if item["IBAN"] == iban_number), None)
        self.assertIsNotNone(balance_data)
        self.assertEqual(balance_data["IBAN"], iban_number)
        self.assertEqual(balance_data["balance"], "-9981.00")
        self.assertEqual(balance_data["timestamp"], "25/03/2025")

