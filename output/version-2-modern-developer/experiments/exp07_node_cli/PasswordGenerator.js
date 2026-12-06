const readline = require('readline');
const crypto = require('crypto');

function generatePassword(length) {
    const charset = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_-=';
    let password = '';
    for (let i = 0; i < length; i++) {
        password += charset[crypto.randomInt(0, charset.length)];
    }
    return password;
}

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question('Enter the desired password length:', (length) => {
    console.log(generatePassword(parseInt(length, 10)));
    rl.close();
});
