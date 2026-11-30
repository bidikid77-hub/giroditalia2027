# Lịch Giro d’Italia 2027

Giro d’Italia lần thứ 110 diễn ra từ **08 đến 30/05/2027**, xuất phát ở **Trieste** và về đích tại **Roma**. Lộ trình công bố gồm **21 chặng, 2 ngày nghỉ**, tổng cự ly **3.418,9 km**.

## Đăng ký lịch

- [Xem lịch và lọc chặng](https://bidikid77-hub.github.io/giroditalia2027/)
- [Địa chỉ HTTPS của lịch ICS](https://bidikid77-hub.github.io/giroditalia2027/giro-d-italia-2027.ics)
- Chọn **Mở Apple Calendar** trên trang để đăng ký. Bạn cũng có thể sao chép địa chỉ HTTPS vào mục **Thêm lịch đăng ký** trên iPhone/iPad hoặc **File → New Calendar Subscription** trên Mac. [Hướng dẫn của Apple](https://support.apple.com/en-la/102301)

```text
webcal://bidikid77-hub.github.io/giroditalia2027/giro-d-italia-2027.ics
```

Lịch dùng sự kiện cả ngày. Mỗi chặng có điểm đi và đến, cự ly, loại đường, độ khó và liên kết bình đồ chính thức. Tổng độ cao leo từng chặng xuất hiện khi nguồn của ban tổ chức nêu rõ số liệu. Đăng ký bằng URL để nhận thay đổi theo chu kỳ làm mới của ứng dụng lịch.

## Lộ trình

| Ngày | Chặng | Lộ trình | Cự ly | Loại |
| --- | --- | --- | ---: | --- |
| 08/05 | [1](https://www.giroditalia.it/en/the-route/#tappa-1) | Trieste → Trieste | 172 km | Đường đồi |
| 09/05 | [2](https://www.giroditalia.it/en/the-route/#tappa-2) | Ljubljana → Koper | 166 km | Đường đồi |
| 10/05 | [3](https://www.giroditalia.it/en/the-route/#tappa-3) | Cervignano del Friuli → Possagno | 163 km | Đường đồi |
| 11/05 | [4](https://www.giroditalia.it/en/the-route/#tappa-4) | Argenta → Misano Adriatico (Autodromo Marco Simoncelli) | 151 km | Đường bằng |
| 12/05 | [5](https://www.giroditalia.it/en/the-route/#tappa-5) | Filottrano → Sarnano-Sassotetto | 139 km | Đường đồi |
| 13/05 | [6](https://www.giroditalia.it/en/the-route/#tappa-6) | Alba Adriatica → Lanciano | 148 km | Đường đồi |
| 14/05 | [7](https://www.giroditalia.it/en/the-route/#tappa-7) | Sulmona → Campo di Giove | 19,6 km | Tính giờ cá nhân |
| 15/05 | [8](https://www.giroditalia.it/en/the-route/#tappa-8) | Trasacco → Napoli | 219 km | Đường bằng |
| 16/05 | [9](https://www.giroditalia.it/en/the-route/#tappa-9) | Itri → Subiaco-Monte Livata | 180 km | Leo núi |
| 17/05 | — | Ngày nghỉ 1 | — | Ngày nghỉ |
| 18/05 | [10](https://www.giroditalia.it/en/the-route/#tappa-10) | Palombara Sabina → Norcia | 218 km | Đường đồi |
| 19/05 | [11](https://www.giroditalia.it/en/the-route/#tappa-11) | Gualdo Tadino → Scarperia (Autodromo del Mugello) | 220 km | Đường bằng |
| 20/05 | [12](https://www.giroditalia.it/en/the-route/#tappa-12) | Montecatini Terme → Zeri (Loc. Passo due Santi) | 173 km | Đường đồi |
| 21/05 | [13](https://www.giroditalia.it/en/the-route/#tappa-13) | Borgo Val di Taro → Reggio Emilia | 176 km | Đường bằng |
| 22/05 | [14](https://www.giroditalia.it/en/the-route/#tappa-14) | Cantù Arena → Piani di Bobbio/Valtorta | 187 km | Leo núi |
| 23/05 | [15](https://www.giroditalia.it/en/the-route/#tappa-15) | Monza (Autodromo Nazionale) → Milano | 37,3 km | Tính giờ cá nhân |
| 24/05 | — | Ngày nghỉ 2 | — | Ngày nghỉ |
| 25/05 | [16](https://www.giroditalia.it/en/the-route/#tappa-16) | Sondrio → Aprica | 192 km | Leo núi |
| 26/05 | [17](https://www.giroditalia.it/en/the-route/#tappa-17) | Chiari → Vo' | 194 km | Đường bằng |
| 27/05 | [18](https://www.giroditalia.it/en/the-route/#tappa-18) | Rovereto → Madonna di Campiglio | 154 km | Leo núi |
| 28/05 | [19](https://www.giroditalia.it/en/the-route/#tappa-19) | Rovereto → Sacile | 199 km | Đường đồi |
| 29/05 | [20](https://www.giroditalia.it/en/the-route/#tappa-20) | Pordenone → Monte Zoncolan | 180 km | Leo núi |
| 30/05 | [21](https://www.giroditalia.it/en/the-route/#tappa-21) | Roma → Roma | 131 km | Đường bằng |

[Trang lộ trình chính thức](https://www.giroditalia.it/en/the-route/) · [Thông báo công bố lộ trình](https://www.giroditalia.it/en/news/from-trieste-to-rome-giro-ditalia-2027-route-unveiled/)

## Bảo trì

Sau khi chỉnh `giro-d-italia-2027.json`, chạy `python3 generate_ics.py` và commit cả JSON lẫn ICS. Dùng `python3 generate_ics.py --check` để kiểm tra hai tệp khớp nhau. Xem thử bằng `python3 -m http.server 8000`.

GitHub Actions kiểm tra lịch ở pull request và triển khai từ nhánh `main`. Từ 08/05 đến 05/06/2027, workflow kiểm tra kết quả lúc 23:59 (giờ Việt Nam). Workflow lưu người thắng từng chặng và ghi các áo dẫn đầu, đội dẫn đầu cho chặng mới nhất đã được bảng tổng sắp chính thức cập nhật. Có thể chạy lại từ tab **Actions** với lựa chọn **Fetch results again for all stages already raced**. Trước giải, workflow tạo một commit rỗng vào ngày đầu tháng để duy trì lịch chạy trên repo công khai.
