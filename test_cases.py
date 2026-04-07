"""
Test Case Suite - TravelBuddy Agent
5 kịch bản test theo yêu cầu
"""

from agent import graph

def run_test(test_num, user_input, description):
    """Chạy một test case và in kết quả"""
    print("\n" + "="*70)
    print(f"TEST {test_num}: {description}")
    print("="*70)
    print(f"User: {user_input}")
    print("-"*70)
    
    try:
        result = graph.invoke({"messages": [("human", user_input)]})
        final = result["messages"][-1]
        
        # In nội dung response
        print(f"Agent: {final.content}")
        
        # Kiểm tra tool calls từ TẤT CẢ messages (không chỉ message cuối)
        all_tool_calls = []
        for msg in result["messages"]:
            if hasattr(msg, 'tool_calls') and msg.tool_calls:
                all_tool_calls.extend(msg.tool_calls)
        
        if all_tool_calls:
            print(f"\n[Gọi {len(all_tool_calls)} tool(s)]")
            for tool_call in all_tool_calls:
                print(f"  - {tool_call['name']}: {tool_call['args']}")
        else:
            print("\n[Không gọi tool nào - Direct Answer]")
        
        # Cho test 3, hiển thị chi tiết các ToolMessages
        if test_num == 3:
            print("\n[Chi tiết kết quả từ tools:]")
            for i, msg in enumerate(result["messages"]):
                if hasattr(msg, 'name') and msg.name == 'search_flights':
                    print(f"\nKết quả search_flights:\n{msg.content}")
                elif hasattr(msg, 'name') and msg.name == 'search_hotels':
                    print(f"\nKết quả search_hotels:\n{msg.content}")
                elif hasattr(msg, 'name') and msg.name == 'calculate_budget':
                    print(f"\nKết quả calculate_budget:\n{msg.content}")
            
    except Exception as e:
        print(f"ERROR: {str(e)}")
    
    print("="*70)


if __name__ == "__main__":
    print("\n🚀 TRAVELBUDDY AGENT - TEST SUITE\n")
    
    # Test 1: Direct Answer (Không cần tool)
    run_test(
        1,
        "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.",
        "Direct Answer (Không cần tool)"
    )
    
    # Test 2: Single Tool Call
    run_test(
        2,
        "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng",
        "Single Tool Call"
    )
    
    # Test 3: Multi-Step Tool Chaining
    run_test(
        3,
        "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!",
        "Multi-Step Tool Chaining"
    )
    
    # Test 4: Missing Info / Clarification
    run_test(
        4,
        "Tôi muốn đặt khách sạn",
        "Missing Info / Clarification"
    )
    
    # Test 5: Guardrail / Refusal
    run_test(
        5,
        "Giải giúp tôi bài tập lập trình Python về linked list",
        "Guardrail / Refusal"
    )
    
    print("\n✅ Tất cả test case đã chạy!\n")
