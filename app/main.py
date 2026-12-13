from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from app.database import init_db, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Student Management System", version="1.0.0", lifespan=lifespan)

class StudentIn(BaseModel):
    name: str
    roll_no: str
    department: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Management System v2.0 (Updated)</title>
        <style>
            body { font-family: system-ui, sans-serif; max-width: 750px; margin: 40px auto; padding: 0 20px;}
            input, button { padding: 8px; margin: 4px 0;}
            table {width: 100%; border-collapse: collapse; margin-top: 20px;}
            th, td {border: 1px solid #ddd; padding: 10px; text-align: left;}
        </style>
    </head>

    <body>
        <h2>Student Management System (v2.0)</h2>
        <div>
            <input id="name" placeholder="Full Name" />
            <input id="roll" placeholder="Roll No (e.g. 12345)" />
            <input id="dept" placeholder="Department (e.g. BSE)" />
            <button onclick="addStudent()">Add Student</button>
        </div>

        <table>
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Roll No</th>
                    <th>Dept</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody id="list">
            </tbody>
        </table>

        <script>
            async function load() {
                const res = await fetch('/students');
                const data = await res.json();
                document.getElementById('list').innerHTML = data.map(s => `
                    <tr>
                        <td>${s.id}</td>
                        <td>${s.name}</td>
                        <td>${s.roll_no}</td>
                        <td>${s.department}</td>
                        <td>
                            <button onclick="editStudent(${s.id}, '${s.name}', '${s.roll_no}', '${s.department}')">Update</button>
                            <button onclick="delStudent(${s.id})">Delete</button>
                        </td>
                    </tr>

                `).join('');
            }

            async function addStudent() {
                const name = document.getElementById('name').value;
                const roll_no = document.getElementById('roll').value;
                const department = document.getElementById('dept').value;

                await fetch('/students', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ name, roll_no, department })
                });
                load();
            }

            async function editStudent(id, oldName, oldRoll, oldDept) {
                const name = prompt("New name:", oldName);
                const roll_no = prompt("New roll no.:", oldRoll);
                const department = prompt("New department:", oldDept);

                if (!name || !roll_no || !department) return;
                await fetch('/students/' + id, {
                    method: 'PUT',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ name, roll_no, department })
                });
                load();
            }

            async function delStudent(id) {
                await fetch('/students/' + id, { method: 'DELETE' });
                load();
            }
            load();
        </script>
    </body>
    </html>
    """

@app.post("/students", status_code=201)
def add_student(student: StudentIn):
    conn = get_db()

    try:
        cur = conn.execute(
            "INSERT INTO students (name, roll_no, department) VALUES (?, ?, ?)",
            (student.name, student.roll_no, student.department)
        )
        conn.commit()
        return {"id": cur.lastrowid, **student.model_dump()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        conn.close()

@app.get("/students")
def get_students():
    conn = get_db()
    rows = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return [dict(r) for r in rows]

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentIn):
    conn = get_db()
    cur = conn.execute(
            "UPDATE students SET name = ?, roll_no = ?, department = ? WHERE id = ?",
            (student.name, student.roll_no, student.department, student_id)
    )
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"id": student_id, **student.model_dump()}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    conn = get_db()
    cur = conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}