Bài 1: Todo List
Input / tham số:

- `task`: công việc người dùng nhập vào.
- `filename`: tên file lưu dữ liệu, mặc định là `todo_list.txt`.

Output / trả về:

- `display_tasks()`: in danh sách công việc ra màn hình.
- `save_to_file()`: lưu danh sách vào file.
- `load_from_file()`: nạp danh sách từ file nếu có.

Bài 2: Đếm từ trong đoạn văn
Input / tham số:

- `text`: một đoạn văn ngắn do người dùng nhập.
- `words`: danh sách từ sau khi tách từ đoạn văn.

Output / trả về:

- `split_text(text)`: trả về danh sách các từ.
- `count_words(words)`: trả về tổng số từ.
- `most_frequent_word(words)`: trả về từ xuất hiện nhiều nhất và số lần xuất hiện.
- Chương trình chính: in tổng số từ và từ xuất hiện nhiều nhất.

Bài 3: Tính BMI
Input / tham số:

- `weight`: cân nặng tính bằng kg.
- `height`: chiều cao tính bằng mét.

Output / trả về:

- `calculate_bmi(weight, height)`: trả về chỉ số BMI hoặc `None` nếu lỗi.
- `classify_bmi(bmi)`: trả về kết quả phân loại.
- Chương trình chính: in BMI và trạng thái cơ thể.

Bài 4: Mini Hangman
Input / tham số:

- `word_list`: danh sách từ, có thể để trống.
- `guess`: chữ cái hoặc cả từ mà người chơi nhập vào.
- `guessed_letters`: tập các chữ cái đã đoán.

Output / trả về:

- `display_word(word, guessed_letters)`: in từ bí mật dưới dạng dấu gạch ngang và chữ cái đã đoán đúng.
- `finish_game(word, start_time, attempts_left)`: in thông báo thắng và lưu kết quả vào file `game_results.txt`.
- Chương trình chính: thông báo đúng/sai sau mỗi lần nhập, in thua nếu hết 5 lượt sai.

Bài 5: Quản lý kho và biểu đồ tròn
Input / tham số:

- `data`: dữ liệu kho ban đầu dạng từ điển, ví dụ `{ten_mat_hang: so_luong}`.
- `item`, `quantity`: tên mặt hàng và số lượng khi cập nhật hoặc giảm số lượng.
- `new_item`, `new_quantity`: mặt hàng mới và số lượng nhập từ bàn phím.

Output / trả về:

- `update_item(item, quantity)`: cập nhật hoặc thêm mới số lượng mặt hàng.
- `reduce_item(item, quantity)`: giảm số lượng mặt hàng, không để âm.
- Chương trình chính: in ra kho sau khi cập nhật.
- `display_pie_chart()`: hiển thị biểu đồ tròn tỷ trọng các mặt hàng bằng matplotlib.
  ![1777013775422](image/README/1777013775422.png)

  Piechart của bài 5
