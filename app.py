from flask import Flask, request, jsonify
import requests

app = Flask(__name__)


@app.route('/get-pokemon', methods=['POST'])
def get_pokemon_data():
    try:
        
        data = request.get_json()
        
        if not data or 'id' not in data:
            return jsonify({'error': 'Please provide an id'}), 400
        
        pokemon_id = data['id']

        url_stats = f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}/"
        
        url_form = f"https://pokeapi.co/api/v2/pokemon-form/{pokemon_id}/"

        resp_stats = requests.get(url_stats)
        resp_form = requests.get(url_form)

        if resp_stats.status_code != 200 or resp_form.status_code != 200:
            return jsonify({'error': 'Pokemon ID not found'}), 404

        json_stats = resp_stats.json()
        json_form = resp_form.json()

        result = {
            "id": pokemon_id,
            "name": json_form.get('name'),
            "sprites": json_form.get('sprites'),
            "stats": json_stats.get('stats')
        }

        return jsonify(result), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
