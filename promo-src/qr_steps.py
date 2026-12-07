# QR зураг → lesson-ийн `image` алхам (data URL). Хэрэглээ:
#   /var/www/mathminds/backend/venv/bin/python promo-src/qr_steps.py <URL> <x> <y> <хэмжээ px>  → stdout: json алхам
import base64, io, json, sys, qrcode
url, x, y, size = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=2)
q.add_data(url); q.make(fit=True)
img = q.make_image(fill_color=(30, 30, 30), back_color=(255, 255, 255)).convert('P', palette=0, colors=2)
buf = io.BytesIO(); img.save(buf, format='PNG', optimize=True)
src = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
print(json.dumps({"image": {"src": src, "at": [x, y], "w": size, "h": size}}))
print(f'{q.modules_count} модуль, PNG {len(buf.getvalue())} байт', file=sys.stderr)
