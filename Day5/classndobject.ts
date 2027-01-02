class Student {
    name: string;
    course: string;

    constructor(name: string, course: string) {
        this.name = name;
        this.course = course;
    }

    displayDetails() {
        console.log(this.name, this.course);
    }
}

let student2 = new Student("Sowjanya", "MCA");

student2.displayDetails();