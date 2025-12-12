-- insert_sample_data.sql
INSERT INTO students (roll_no, name, class) VALUES
('R001','Aman Kumar','B.Tech 1'),
('R002','Sita Sharma','B.Tech 1'),
('R003','Rahul Reddy','B.Tech 1');

INSERT INTO subjects (subject_code, subject_name) VALUES
('MTH101','Mathematics'),
('PHY101','Physics'),
('CSE101','Computer Science');

INSERT INTO marks (student_id, subject_id, marks_obtained) VALUES
(1,1,85),(1,2,78),(1,3,92),
(2,1,65),(2,2,70),(2,3,58),
(3,1,90),(3,2,88),(3,3,94);
