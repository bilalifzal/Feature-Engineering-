import numpy as np

print("==================================================")
print("🚀 STUDENT PERFORMANCE TRACKER (NumPy Mini Project)")
print("==================================================\n")

# ---------------------------------------------------------
# STEP 1: Data Matrix Taiyar Karna (Array Creation)
# ---------------------------------------------------------
# np.random.seed ka faida yeh hai ke har dafa same random numbers generate honge
np.random.seed(10) 

# Hum 5 students ke 4 subjects ke random marks (40 se 100) generate kr rahe hain
# rows = 5 (students), columns = 4 (subjects)
marks = np.random.randint(40, 100, size=(5, 4))

print("--- 1. Raw Marks Matrix (5 Students x 4 Subjects) ---")
print(marks)
print(f"Matrix Shape: {marks.shape} (Yaani {marks.shape[0]} Rows, {marks.shape[1]} Columns)")
print(f"Dimensions: {marks.ndim}D Array")


# ---------------------------------------------------------
# STEP 2: Specific Data Nikalna (Slicing & Indexing)
# ---------------------------------------------------------
print("\n--- 2. Slicing & Indexing Samples ---")

# Pehle student (Row 0) ke saare subjects ke marks
first_student = marks[0, :]
print("Pehle Student ke marks:", first_student)

# Dusre subject (Column 1) ke saare students ke marks
second_subject = marks[:, 1]
print("Dusre Subject me puri class ke marks:", second_subject)

# Pehle 3 students ke pehle 2 subjects ka sub-matrix
sub_matrix = marks[0:3, 0:2]
print("Top 3 Students aur pehle 2 Subjects ka data:\n", sub_matrix)


# ---------------------------------------------------------
# STEP 3: Vectorized Math (Sab ko 5 Bonus Marks Do)
# ---------------------------------------------------------
print("\n--- 3. Vectorized Math (Adding Grace Marks) ---")

# Bina kisi loop ke saare elements me 5 add ho jayein ge
bonus_marks = marks + 5

# np.clip se yeh hoga ke agar kisi ke marks 98 the to وہ 103 nahi honge, 100 pr ruk jayein ge
final_marks = np.clip(bonus_marks, 0, 100)
print("Bonus ke baad final marks:\n", final_marks)


# ---------------------------------------------------------
# STEP 4: Averages Nikalo (Axis 0 vs Axis 1)
# ---------------------------------------------------------
print("\n--- 4. Section Averages (The Power of Axis) ---")

# axis=1 ka matlab hai horizontally (row-wise) calculation. Yaani har student ka average score.
student_averages = np.mean(final_marks, axis=1)

# axis=0 ka matlab hai vertically (column-wise) calculation. Yaani har subject ka class average.
subject_averages = np.mean(final_marks, axis=0)

print("Har student ka individual average:", student_averages.round(1))
print("Har subject ka overall class average:", subject_averages.round(1))


# ---------------------------------------------------------
# STEP 5: Boolean Masking & Filtering (Failures Identification)
# ---------------------------------------------------------
print("\n--- 5. Boolean Filtering (Marks < 60) ---")

# Yeh check karega ke kahan kahan marks 60 se kam hain aur wahan True likh dega
fail_mask = final_marks < 60
print("True/False ki Mask Matrix:\n", fail_mask)

# Jab hum is mask ko main array me pass karenge, to yeh sirf True wali values nikaal laya ga
weak_marks = final_marks[fail_mask]
print("Woh saare marks jo 60 se kam hain:", weak_marks)

# Total kitne subjects me bache fail hue? True values ko sum kr lo
total_fails = np.sum(fail_mask)
print(f"Puri class me total {total_fails} dafa bache kisi subject me fail hue.")

print("\n==================================================")
print("✅ Project Executed Successfully!")
print("==================================================")