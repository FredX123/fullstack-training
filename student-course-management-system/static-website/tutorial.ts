interface Employee {
    employeeId: number;
    startDate: Date;

    name: string;
    department: string;
}

const employee


// class StorageContainer<T> {
//     private contents: T[];

//     constructor() {
//         this.contents = [];
//     }

//     addItem(item: T): void {
//         this.contents.push(item);
//     }

//     getItem(idx: number): T | undefined {
//         return this.contents[idx];
//     }

    
// }

// const usernames = new StorageContainer<string>();
// usernames.addItem("pedrotech");
// usernames.addItem("echobr");
// console.log(usernames.getItem(0));

// const friendsCount = new StorageContainer<number>();
// friendsCount.addItem(23);
// friendsCount.addItem(678);
// console.log(friendsCount.getItem(0));

// type IDFieldType = string | number

// const printID = (id: IDFieldType) => {
//     console.log("ID: " + id);
// }

// printID("true");


// interface BusinessPartner {
//     name: string;
//     creditScore: number
// }

// interface UserIdentity {
//     id: number;
//     email: string;
// }

// type Employee = BusinessPartner & UserIdentity;

// const signContract = (employee: Employee): void => {
//     console.log("Contract signed by " + employee.name + " with email: " + employee.email);
// };

// signContract({name: "Pedro", creditScore: 800, id: 34, email: "sdf@gmail.com"});

// interface UserInterface {
//     id: number;
//     name: string;
//     age?: number;
//     greet(message: string): void;
// }

// const User: UserInterface = {
//     id: 2,
//     name: "Pedro",
//     greet(message) {
//         console.log(message);
//     }
// };

// User.greet("Hello");

// if (!User.age) {
//     console.log("No Age Of The User");
// } else {
//     console.log(User.age);
// }