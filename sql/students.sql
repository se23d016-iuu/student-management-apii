-- =====================================================================
-- students хүснэгт үүсгэх, жишээ өгөгдөл оруулах
-- Neon дээр: Dashboard -> SQL Editor -> энэ файлын агуулгыг хуулж Run дарна
-- =====================================================================

CREATE TABLE IF NOT EXISTS students (                      -- хүснэгт байхгүй бол үүсгэнэ (дахин ажиллуулж болно)
    id            SERIAL PRIMARY KEY,                      -- автоматаар өсөх дугаар
    name          VARCHAR(100) NOT NULL,                   -- оюутны нэр, заавал
    age           SMALLINT NOT NULL CHECK (age BETWEEN 15 AND 100), -- нас, 15-100 хооронд
    student_code  VARCHAR(20) UNIQUE,                      -- оюутны код, давхардахгүй (заавал биш)
    major         VARCHAR(100),                            -- мэргэжил (заавал биш)
    email         VARCHAR(150) UNIQUE,                     -- имэйл, давхардахгүй (заавал биш)
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()       -- бүртгэгдсэн цаг, автоматаар
);

-- Өмнө кодонд байсан 3 оюутныг оруулна. Хүснэгт хоосон үед л оруулна (давхардахгүй).
INSERT INTO students (name, age)
SELECT * FROM (VALUES
    ('Azbayar', 21),
    ('Undrah',  22),
    ('Enhjin',  20)
) AS v(name, age)
WHERE NOT EXISTS (SELECT 1 FROM students);

SELECT * FROM students ORDER BY id;                        -- шалгах
