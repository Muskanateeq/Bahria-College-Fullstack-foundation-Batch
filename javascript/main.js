// let age = 15
// const name = "Faiza"

// age = 16
// age = 17

// // name = "Ayesha"

// console.log(name)
// console.log(age)


// let cofee = "Macha"
// let num = 50
// let is_students = false
// let fruits = ["Apple", "Kiwi", "Watermelon", "Strawberry"]
// let book = {name: "Harry Potter", Author: "J.K Rowling"}

// console.log(cofee)
// console.log(num)
// console.log(is_students)
// console.log(fruits)
// console.log(book)

// let marks = 90

// if (marks >= 80) {
//     console.log("A Grade")
// }else if (marks >= 70) {
//     console.log("B Grade")
// }else if (marks >= 60) {
//     console.log("C Grade")
// }else {
//     console.log("Fail")
// }

// let colors = ["Black", "White", "Purple", "Grey",]

// for (let color of colors) {
//     console.log(color)
// }

// num = 0

// while (num <= 3) {
//     console.log(num)
//     num += 1
// }

// num2 = 4

// do {
//     console.log(num2)
//     num2 += 1
// }while (num2 <= 3)

// function greet(name){
//     return `Hello, ${name}! `
// }
// console.log(greet("Eshal"))

// todo list
// import inquirer from "inquirer";

// let list = [];
// let condition = true;
// while (condition) {
//     let addtask = await inquirer.prompt([
//         {
//             message: "What do you want to add in todolist", name: "todolist", type: "input"
//         },
//         {
//             message: "Are you sure  you want to add more todolist", name: "Moretodolist", type: "confirm", default: "false"
//         },
//     ]);
//     list.push(addtask.todolist);
//     condition = addtask.Moretodolist;
//     console.log(list);
// }


// Student Management System
const fs = require('fs');
const readline = require('readline');
const FILE_NAME = 'students.json';
const rl = readline.createInterface({
 input: process.stdin,
 output: process.stdout
});
function loadData() {
 if (fs.existsSync(FILE_NAME)) {
 const data = fs.readFileSync(FILE_NAME, 'utf-8');
 return JSON.parse(data);
 }
 return [];
}
function saveData(students) {
 fs.writeFileSync(FILE_NAME, JSON.stringify(students, null, 4));
}
function askQuestion(query) {
 return new Promise(resolve => rl.question(query, resolve));
}
async function addStudent(students) {
 const id = await askQuestion("Enter Student ID: ");
 const name = await askQuestion("Enter Name: ");
 const age = await askQuestion("Enter Age: ");
 const grade = await askQuestion("Enter Grade: ");
 students.push({ id, name, age, grade });
 saveData(students);
 console.log("Student added successfully!\n");
}
function viewStudents(students) {
 if (students.length === 0) {
 console.log("No students found.\n");
 return;
 }
 console.log("\n--- Student List ---");
 students.forEach(s => {
 console.log(`ID: ${s.id} | Name: ${s.name} | ` +
 `Age: ${s.age} | Grade: ${s.grade}`);
 });
 console.log();
}
async function updateStudent(students) {
 const id = await askQuestion("Enter Student ID to update: ");
 const student = students.find(s => s.id === id);
 if (student) {
 student.name = await askQuestion("Enter new Name: ");
 student.age = await askQuestion("Enter new Age: ");
 student.grade = await askQuestion("Enter new Grade: ");
 saveData(students);
 console.log("Student updated successfully!\n");
 } else {
 console.log("Student not found.\n");
 }
}
async function deleteStudent(students) {
 const id = await askQuestion("Enter Student ID to delete: ");
 const index = students.findIndex(s => s.id === id);
 if (index !== -1) {
 students.splice(index, 1);
 saveData(students);
 console.log("Student deleted successfully!\n");
 } else {
 console.log("Student not found.\n");
 }
}
async function main() {
     let students = loadData();
 while (true) {
 console.log("=== Student Management System ===");
 console.log("1. Add Student");
 console.log("2. View Students");
 console.log("3. Update Student");
 console.log("4. Delete Student");
 console.log("5. Exit");
 const choice = await askQuestion("Enter your choice: ");
 if (choice === "1") await addStudent(students);
 else if (choice === "2") viewStudents(students);
 else if (choice === "3") await updateStudent(students);
 else if (choice === "4") await deleteStudent(students);
 else if (choice === "5") {
 console.log("Exiting... Goodbye!");
 rl.close();
 break;
 } else {
 console.log("Invalid choice. Try again.\n");
 }
 }
}


main();

