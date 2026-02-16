// ==========================================
// 1. STUDENT GRADE CALCULATOR
// ==========================================
function task1() {
    let m1 = 80, m2 = 70, m3 = 90, m4 = 85, m5 = 75;
    let total = m1 + m2 + m3 + m4 + m5;
    let percentage = total / 5;
    let grade;

    if (percentage >= 90) grade = "A";
    else if (percentage >= 75) grade = "B";
    else if (percentage >= 50) grade = "C";
    else grade = "Fail";

    console.log("1. Total:", total, "Percentage:", percentage, "Grade:", grade);
}

// ==========================================
// 2. NUMBER OPERATIONS (Factorial, Prime, Palindrome)
// ==========================================
function factorial(n) {
    let res = 1;
    for (let i = 1; i <= n; i++) res *= i;
    return res;
}

function isPrime(n) {
    if (n < 2) return false;
    for (let i = 2; i < n; i++) {
        if (n % i === 0) return false;
    }
    return true;
}

function isPalindromeNum(n) {
    let original = n.toString();
    let reversed = "";
    for (let i = original.length - 1; i >= 0; i--) {
        reversed += original[i];
    }
    return original === reversed;
}

// ==========================================
// 3. ARRAY ANALYSIS
// ==========================================
function task3(arr) {
    let max = arr[0], min = arr[0], sum = 0;
    let even = [], odd = [];

    for (let i = 0; i < arr.length; i++) {
        sum += arr[i];
        if (arr[i] > max) max = arr[i];
        if (arr[i] < min) min = arr[i];
        
        if (arr[i] % 2 === 0) even.push(arr[i]);
        else odd.push(arr[i]);
    }
    console.log("3. Sum:", sum, "Max:", max, "Min:", min, "Even:", even);
}

// ==========================================
// 4. EMPLOYEE SALARY
// ==========================================
function task4(basic) {
    let hra = basic * 0.20; 
    let da = basic * 0.10;
    let gross = basic + hra + da;
    let pf = gross * 0.12;
    let net = gross - pf;
    console.log("4. Gross:", gross, "Net:", net);
}

// ==========================================
// 5. STRING MANIPULATION
// ==========================================
function task5(str) {
    let vCount = 0;
    let vowels = "aeiouAEIOU";
    for (let char of str) {
        if (vowels.includes(char)) vCount++;
    }
    let reversed = str.split("").reverse().join("");
    console.log("5. Vowels:", vCount, "Reverse:", reversed);
}

// ==========================================
// 6. SIMPLE CALCULATOR
// ==========================================
function task6(a, b, op) {
    let res;
    switch(op) {
        case '+': res = a + b; break;
        case '-': res = a - b; break;
        case '*': res = a * b; break;
        case '/': res = a / b; break;
    }
    console.log("6. Calc:", res);
}

// ==========================================
// 7. SHOPPING CART
// ==========================================
function task7(bill) {
    let final = bill;
    if (bill > 2000) {
        final = bill - (bill * 0.10);
    }
    console.log("7. Final Bill:", final);
}

// ==========================================
// 8. STUDENT OBJECT
// ==========================================
let student = {
    name: "Rahul",
    marks: [80, 70, 90],
    calculate: function() {
        let total = this.marks[0] + this.marks[1] + this.marks[2];
        console.log("8. Student:", this.name, "Total:", total);
    }
};

// ==========================================
// 9. NUMBER GUESSING
// ==========================================
function task9(guess) {
    let computer = Math.floor(Math.random() * 10) + 1;
    let result = (guess === computer) ? "Win" : "Lose";
    console.log("9. Computer chose:", computer, "Result:", result);
}

// ==========================================
// 10. FORM VALIDATION
// ==========================================
function task10(name, email) {
    if (name === "" || !email.includes("@")) {
        console.log("10. Invalid Form");
    } else {
        console.log("10. Valid Form");
    }
}

// RUN ALL SERIALLLY
task1();
console.log("2. Factorial of 5:", factorial(5));
task3([10, 20, 30, 5, 11]);
task4(30000);
task5("hello");
task6(10, 2, '+');
task7(2500);
student.calculate();
task9(5);
task10("Amit", "amit@test.com");