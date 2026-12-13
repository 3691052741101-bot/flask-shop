from flask import Flask, render_template, abort

app = Flask(__name__)

# ข้อมูลสินค้าตัวอย่าง (ปรับชื่อ ราคา และรูปภาพให้ตรงกับที่มีได้ครับ)
products = [
        {
    "id": 1,
    "name": "Notebook",
    "price": 25900,
    "stock": 5,
    "image": "images/notebook.png",
    "description": "โน้ตบุ๊กสำหรับทำงานและเรียนเขียนโค้ด น้ำหนักเบา แบตเตอรี่ใช้งานได้ยาวนาน",
    "specs": {
        "หน้าจอ": "15.6 นิ้ว Full HD",
        "แรม": "16 GB",
        "ที่เก็บข้อมูล": "SSD 512 GB",
        "การรับประกัน": "2 ปี",
    },
},
    {
        "id": 2,
        "name": "Smart Watch",
        "price": 4500,
        "stock": 0,
        "image": "images/smartWatch.png",
        "description": "สมาร์ทวอทช์ติดตามสุขภาพ วัดชีพจร และการออกกำลังกาย พร้อมแจ้งเตือนจากมือถือ",
        "specs": {
            "หน้าจอ": "AMOLED 1.4 นิ้ว",
            "แบตเตอรี่": "ใช้งานได้ประมาณ 7 วัน",
            "การกันน้ำ": "5 ATM",
            "เซนเซอร์": "วัดชีพจร และออกซิเจนในเลือด",
            "การรับประกัน": "1 ปี",
        },
    },
    {
        "id": 3,
        "name": "Smartphone",
        "price": 18900,
        "stock": 8,
        "image": "images/smartphone.png",
        "description": "สมาร์ทโฟนหน้าจอคมชัด ประมวลผลรวดเร็ว รองรับการใช้งานตลอดทั้งวัน",
        "specs": {
            "หน้าจอ": "4 นิ้ว",
            "แบตเตอรี่": "ใช้งานได้ประมาณ 2 วัน",
            "การกันน้ำ": "15 ATM",
            "การรับประกัน": "1 ปี",
        },
    },
    {
        "id": 4,
        "name": "Headphone",
        "price": 2990,
        "stock": 3,
        "image": "images/headphone.png",
        "description": "หูฟังครอบหูเสียงชัดเจน สวมใส่สบาย เหมาะสำหรับฟังเพลงและประชุมออนไลน์",
        "specs": {
            "ประเภท": "ครอบหู ไร้สาย",
            "การเชื่อมต่อ": "Bluetooth 5.3",
            "แบตเตอรี่": "ใช้งานได้ประมาณ 30 ชั่วโมง",
            "การตัดเสียง": "ตัดเสียงรบกวน (ANC)",
            "ไมโครโฟน": "มีในตัว",
            "การรับประกัน": "1 ปี",
        },
    },
]


@app.route("/")
def index():
    return render_template("index.html", products=products)


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product is None:
        abort(404)
    return render_template("detail.html", product=product)


if __name__ == "__main__":
    app.run(debug=True)