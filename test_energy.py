import unittest
from energy_monitor import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):

    def test_case_no_discount(self):
        """Trường hợp 1: Tổng sản lượng điện tiêu thụ dưới mốc 50,000 kWh -> Chiết khấu 0%"""
        mock_devices = [
            {'id': 'M01', 'location': 'Shop A', 'old_index': 0, 'new_index': 10000, 'status': 'Normal'}, # tiêu thụ 10k
            {'id': 'M02', 'location': 'Shop B', 'old_index': 0, 'new_index': 20000, 'status': 'Normal'}  # tiêu thụ 20k
        ] 
        
        total_consumption, discount, final_cost = calculate_energy_financials(mock_devices)
        
        self.assertEqual(total_consumption, 30000)
        self.assertEqual(discount, 0)
        self.assertEqual(final_cost, 30000 * 3000) # 90,000,000 VND

    def test_case_with_discount_edge(self):
        """Trường hợp 2: Tổng sản lượng đạt đúng mốc biên 50,000 kWh -> Chiết khấu 3%"""
        mock_devices = [
            {'id': 'M01', 'location': 'Shop A', 'old_index': 0, 'new_index': 50000, 'status': 'Normal'}
        ]
        
        total_consumption, discount, final_cost = calculate_energy_financials(mock_devices)
        
        expected_cost = (50000 * 3000) * 0.97 # Giảm 3% còn 97%
        self.assertEqual(total_consumption, 50000)
        self.assertEqual(discount, 3)
        self.assertEqual(final_cost, expected_cost)

    def test_case_empty_devices(self):
        """Trường hợp 3: Danh sách rỗng không có thiết bị nào tiêu thụ"""
        mock_devices = []
        
        total_consumption, discount, final_cost = calculate_energy_financials(mock_devices)
        
        self.assertEqual(total_consumption, 0)
        self.assertEqual(discount, 0)
        self.assertEqual(final_cost, 0)

if __name__ == '__main__':
    unittest.main()