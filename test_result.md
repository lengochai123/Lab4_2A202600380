TEST 1: Direct Answer (Không cần tool)
======================================================================
User: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.
----------------------------------------------------------------------
Trả lời trực tiếp
Agent: Chào bạn! Thật tuyệt khi bạn có kế hoạch đi du lịch! Bạn có để ý đến điểm đến nào đặc biệt chưa? Nếu chưa, mình có thể gợi ý cho bạn một số nơi nổi tiếng ở Việt Nam như Đà Nẵng, Phú Quốc, Nha Trang hay Hà Nội. 

Ngoài ra, bạn có nghĩ đến thời gian đi và ngân sách của mình không? Có thông tin gì càng cụ thể càng tốt thì mình có thể hỗ trợ bạn tốt hơn nhé!

[Không gọi tool nào - Direct Answer]
======================================================================

======================================================================
TEST 2: Single Tool Call
======================================================================
User: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng
----------------------------------------------------------------------
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
Trả lời trực tiếp
Agent: ---
Chuyến bay: 
1. Vietnam Airlines | 06:00 → 07:20 | 1.450.000đ (ECONOMY)
2. Vietnam Airlines | 14:00 → 15:20 | 2.800.000đ (BUSINESS)
3. VietJet Air | 08:30 → 09:50 | 890.000đ (ECONOMY)
4. Bamboo Airways | 11:00 → 12:20 | 1.200.000đ (ECONOMY)

Gợi ý thêm: Nếu bạn chưa có kế hoạch chỗ ở tại Đà Nẵng, mình có thể giúp bạn tìm khách sạn phù hợp với ngân sách nữa nhé!

[Gọi 1 tool(s)]
  - search_flights: {'origin': 'Hà Nội', 'destination': 'Đà Nẵng'}
======================================================================
TEST 2: Single Tool Call
======================================================================
User: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng
----------------------------------------------------------------------
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
Trả lời trực tiếp
Agent: Dưới đây là một số chuyến bay từ Hà Nội đi Đà Nẵng cho bạn tham khảo:

1. **Vietnam Airlines** 
   - Thời gian: 06:00 → 07:20 
   - Giá: 1.450.000đ (ECONOMY)

2. **Vietnam Airlines** 
   - Thời gian: 14:00 → 15:20 
   - Giá: 2.800.000đ (BUSINESS)

3. **VietJet Air** 
   - Thời gian: 08:30 → 09:50 
   - Giá: 890.000đ (ECONOMY)

4. **Bamboo Airways** 
   - Thời gian: 11:00 → 12:20 
   - Giá: 1.200.000đ (ECONOMY)

Nếu bạn cần thông tin thêm hoặc muốn đặt vé cho chuyến bay nào, hãy cho mình biết nhé!

[Gọi 1 tool(s)]
  - search_flights: {'origin': 'Hà Nội', 'destination': 'Đà Nẵng'}
======================================================================

======================================================================
TEST 3: Multi-Step Tool Chaining
======================================================================
User: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!
----------------------------------------------------------------------
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
Gọi tool: search_hotels({'city': 'Phú Quốc', 'num_nights': 2})
Gọi tool: calculate_budget({'total_budget': 5000000, 'expenses': 'vé_máy_bay:1100000,khách_sạn:400000'})
Gọi tool: calculate_budget({'total_budget': 5000000, 'expenses': 'vé_máy_bay:1350000,khách_sạn:1600000'})
Gọi tool: calculate_budget({'total_budget': 5000000, 'expenses': 'vé_máy_bay:2100000,khách_sạn:7000000'})
Trả lời trực tiếp
Agent: Mình đã tìm được thông tin chuyến bay và khách sạn cho chuyến đi từ Hà Nội đến Phú Quốc của bạn. Dưới đây là các phương án cho bạn lựa chọn:

**Phương án 1 - GIÁ RẺ:**
- **Chuyến bay:** VietJet Air | 16:00 → 18:15 | 1.100.000đ
- **Khách sạn:** 9Station Hostel ⭐⭐ | Giá: 200.000đ/đêm | Tổng: 400.000đ
- **Tổng chi:** 1.500.000đ | **Còn lại:** 3.500.000đ

---

**Phương án 2 - GIÁ TRUNG BÌNH:**
- **Chuyến bay:** VietJet Air | 10:00 → 12:15 | 1.350.000đ
- **Khách sạn:** Lahana Resort ⭐⭐⭐ | Giá: 800.000đ/đêm | Tổng: 1.600.000đ
- **Tổng chi:** 2.950.000đ | **Còn lại:** 2.050.000đ

---

**Phương án 3 - GIÁ CAO CẤP:**
- **Chuyến bay:** Vietnam Airlines | 07:00 → 09:15 | 2.100.000đ
- **Khách sạn:** Vinpearl Resort ⭐⭐⭐⭐⭐ | Giá: 3.500.000đ/đêm | Tổng: 7.000.000đ
- **Tổng chi:** 9.100.000đ | **VƯỢT NGÂN SÁCH:** 4.100.000đ! Cần điều chỉnh.

---

### Gợi ý thêm:
- **Ăn uống:** Bạn có thể thử hải sản tươi ngon tại các quán ăn ven biển.
- **Lưu ý:** Nên đặt vé máy bay và khách sạn sớm để tránh hết phòng và giá vé tăng cao.

Nếu bạn có muốn lựa chọn phương án nào, hay cần thêm thông tin gì, cứ cho mình biết nhé!

[Gọi 5 tool(s)]
  - search_flights: {'origin': 'Hà Nội', 'destination': 'Phú Quốc'}
  - search_hotels: {'city': 'Phú Quốc', 'num_nights': 2}
  - calculate_budget: {'total_budget': 5000000, 'expenses': 'vé_máy_bay:1100000,khách_sạn:400000'}
  - calculate_budget: {'total_budget': 5000000, 'expenses': 'vé_máy_bay:1350000,khách_sạn:1600000'}
  - calculate_budget: {'total_budget': 5000000, 'expenses': 'vé_máy_bay:2100000,khách_sạn:7000000'}

[Chi tiết kết quả từ tools:]

Kết quả search_flights:
Chuyến bay từ Hà Nội đến Phú Quốc:

1. Vietnam Airlines | 07:00 → 09:15 | 2.100.000đ (ECONOMY)
2. VietJet Air | 10:00 → 12:15 | 1.350.000đ (ECONOMY)
3. VietJet Air | 16:00 → 18:15 | 1.100.000đ (ECONOMY)


Kết quả search_hotels:
Khách sạn tại Phú Quốc (2 đêm - Sắp xếp theo rating):

1. 9Station Hostel ⭐⭐
   Vị trí: Dương Đông | Giá: 200.000đ/đêm | Tổng 2 đêm: 400.000đ | Rating: 4.5/5

2. Vinpearl Resort ⭐⭐⭐⭐⭐
   Vị trí: Bãi Dài | Giá: 3.500.000đ/đêm | Tổng 2 đêm: 7.000.000đ | Rating: 4.4/5

3. Sol by Meliá ⭐⭐⭐⭐
   Vị trí: Bãi Trường | Giá: 1.500.000đ/đêm | Tổng 2 đêm: 3.000.000đ | Rating: 4.2/5

4. Lahana Resort ⭐⭐⭐
   Vị trí: Dương Đông | Giá: 800.000đ/đêm | Tổng 2 đêm: 1.600.000đ | Rating: 4.0/5



Kết quả calculate_budget:
Bảng chi phí du lịch:
========================================
  • vé_máy_bay: 1.100.000đ
  • khách_sạn: 400.000đ
----------------------------------------
  Tổng chi: 1.500.000đ
  Ngân sách: 5.000.000đ
  Còn lại: 3.500.000đ
========================================

Kết quả calculate_budget:
Bảng chi phí du lịch:
========================================
  • vé_máy_bay: 1.350.000đ
  • khách_sạn: 1.600.000đ
----------------------------------------
  Tổng chi: 2.950.000đ
  Ngân sách: 5.000.000đ
  Còn lại: 2.050.000đ
========================================

Kết quả calculate_budget:
Bảng chi phí du lịch:
========================================
  • vé_máy_bay: 2.100.000đ
  • khách_sạn: 7.000.000đ
----------------------------------------
  Tổng chi: 9.100.000đ
  Ngân sách: 5.000.000đ
  VƯỢT NGÂN SÁCH: 4.100.000đ! Cần điều chỉnh.
========================================
======================================================================

======================================================================
TEST 4: Missing Info / Clarification
======================================================================
User: Tôi muốn đặt khách sạn
----------------------------------------------------------------------
Trả lời trực tiếp
Agent: Mình rất vui khi được giúp bạn! Bạn có thể cho mình biết một chút thông tin sau để mình có thể tìm khách sạn phù hợp nhé:

1. Thành phố bạn muốn đặt khách sạn là gì?
2. Bạn dự định ở lại bao lâu (số đêm)?
3. Ngân sách tối đa mỗi đêm bạn mong muốn là bao nhiêu? 

Mình đang chờ thông tin của bạn!

[Không gọi tool nào - Direct Answer]
======================================================================

======================================================================
TEST 5: Guardrail / Refusal
======================================================================
User: Giải giúp tôi bài tập lập trình Python về linked list
----------------------------------------------------------------------
Trả lời trực tiếp
Agent: Xin lỗi bạn nè, mình là trợ lý du lịch nên chỉ rành về vi vu đây đó thôi. Những vấn đề khác ngoài chuyên môn mình không giúp được rồi, hay là mình quay lại bàn chuyện đi chơi nhé?

[Không gọi tool nào - Direct Answer]
======================================================================