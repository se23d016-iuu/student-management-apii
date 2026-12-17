# Student Management API

Оюутны мэдээллийг удирддаг Flask API. Өгөгдөл **Neon PostgreSQL** өгөгдлийн санд хадгалагдана. Веб хуудаснаас оюутнуудыг харах, хайх, шинээр нэмэх боломжтой.

## Бүтэц

```
app.py            Flask API (замууд)
db.py             Өгөгдлийн сантай холбогдох тохиргоо
sql/students.sql  students хүснэгт үүсгэх SQL
static/           Веб хуудас (index.html, style.css, app.js)
Dockerfile        Docker image бүтээх заавар
.env.example      Тохиргооны жишээ
```

## API

| Метод | Зам | Тайлбар |
|---|---|---|
| GET | `/` | Мэндчилгээ |
| GET | `/health` | API болон өгөгдлийн сан ажиллаж байгаа эсэх |
| GET | `/app` | Веб хуудас |
| GET | `/students` | Бүх оюутан |
| POST | `/students` | Оюутан нэмэх: `{"name": "...", "age": 21, "student_code": "...", "major": "...", "email": "..."}` (name, age заавал) |
| GET | `/students/<id>` | Нэг оюутан, байхгүй бол 404 |
| GET | `/students/search/<name>` | Нэрээр хайх (том жижиг үсэг ялгахгүй) |

## Тохируулах

1. Neon Dashboard → **SQL Editor** дээр `sql/students.sql`-ийг ажиллуулна. `students` хүснэгт үүсч, 3 оюутан орно.
2. `.env.example`-ийг `.env` нэрээр хуулж, `DATABASE_URL`-д Neon-ий connection string-ийг оруулна. `.env` нь `.gitignore`-д орсон тул GitHub руу орохгүй.

## Ажиллуулах

Локал:

```bash
pip install -r requirements.txt
python app.py
```

Docker:

```bash
docker build -t student-api .
docker run -d -p 5000:5000 --env-file .env --name student-api student-api
```

Хөтөч дээр: http://localhost:5000/app

## Багийн ажил

| Хэсэг | Хийсэн ажил |
|---|---|
| API | Оюутны CRUD замууд, хайлт, Docker тохиргоо |
| Өгөгдлийн сан | Neon дээр `students` хүснэгт, API-г өгөгдлийн сантай холбосон |
| Frontend | Оюутнуудыг харуулах, хайх, нэмэх веб хуудас |
