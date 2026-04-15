# Kalkulator Nilai Siswa

PASSING_GRADES = ["A", "B", "C"]

def calculate_average(scores: list[float]) -> float:
    """Menghitung nilai rata-rata dari daftar nilai."""
    return sum(scores) / len(scores)

def get_letter_grade(average_score: float) -> str:
    """Mengkonversi nilai numerik menjadi grade huruf (A-E)."""
    if average_score >= 90:
        return "A"
    elif average_score >= 80:
        return "B"
    elif average_score >= 70:
        return "C"
    elif average_score >= 60:
        return "D"
    else:
        return "E"

def is_passing(grade: str) -> bool:
    """Mengembalikan True jika grade termasuk kategori lulus."""
    return grade in PASSING_GRADES

def print_student_result(name: str, average_score: float) -> None:
    """Menampilkan hasil nilai seorang siswa ke konsol."""
    grade = get_letter_grade(average_score)
    status = "LULUS" if is_passing(grade) else "TIDAK LULUS"

    print(f"Nama  : {name}")
    print(f"Nilai : {average_score:.2f}")
    print(f"Grade : {grade}")
    print(f"Status: {status}")
    print("-" * 30)

def process_students(student_data: list[list]) -> list[float]:
    """
    Memproses daftar data siswa, menampilkan hasil masing-masing,
    dan mengembalikan daftar nilai rata-rata semua siswa.
    """
    all_averages = []

    for student in student_data:
        name = student[0]
        scores = student[1:]

        average = calculate_average(scores)
        all_averages.append(average)
        print_student_result(name, average)

    return all_averages

def main():
    student_data = [
        ["Budi",  85, 90, 78, 92, 88],
        ["Ani",   60, 55, 70, 65, 58],
        ["Cici",  95, 98, 92, 97, 94],
    ]

    all_averages = process_students(student_data)

    class_average = calculate_average(all_averages)
    print(f"Rata-rata Kelas: {class_average:.2f}")

if __name__ == "__main__":
    main()