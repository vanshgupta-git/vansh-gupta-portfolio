const readline = require('readline');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Enter text to convert to uppercase: ", (input) => {
    console.log("Uppercase: ", input.toUpperCase());
    rl.close();
});
