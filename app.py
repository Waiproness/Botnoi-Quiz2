from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# โจทย์: สร้าง Method POST เพื่อรับค่า id
@app.route('/get-pokemon', methods=['POST'])
def get_pokemon_data():
    try:
        # 1. รับค่า Json id จาก Client
        data = request.get_json()
        
        # เช็คว่าส่ง id มาจริงไหม
        if not data or 'id' not in data:
            return jsonify({'error': 'Please provide an id'}), 400
        
        pokemon_id = data['id']

        # 2. เตรียม URL (ใช้ f-string เพื่อใส่ id ตามที่โจทย์สั่ง)
        # url_stats: สำหรับดึง stats
        url_stats = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}/"
        
        # url_form: สำหรับดึง name, sprites
        url_form = f"https://pokeapi.co/api/v2/pokemon-form/{pokemon_id}/"

        # 3. ยิง Request ไปหาทั้ง 2 ลิงก์
        resp_stats = requests.get(url_stats)
        resp_form = requests.get(url_form)

        # เช็คว่าเจอโปเกมอนตัวนี้ไหม (ถ้าไม่เจอ API จะส่ง 404)
        if resp_stats.status_code != 200 or resp_form.status_code != 200:
            return jsonify({'error': 'Pokemon ID not found'}), 404

        # แปลงข้อมูลเป็น Dictionary
        json_stats = resp_stats.json()
        json_form = resp_form.json()

        # 4. ประกอบร่าง JSON ตามโจทย์ (Mapping Data)
        result = {
            "id": pokemon_id,
            # โจทย์: name, sprites มาจาก url_form (pokemon-form)
            "name": json_form.get('name'),
            "sprites": json_form.get('sprites'),
            
            # โจทย์: stats มาจาก url_stats (pokemon)
            "stats": json_stats.get('stats')
        }

        # 5. ส่งกลับเป็น JSON
        return jsonify(result), 200

    except Exception as e:
        # ป้องกัน Server Crash
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # รันที่ Port 5000
    app.run(debug=True, port=5000)