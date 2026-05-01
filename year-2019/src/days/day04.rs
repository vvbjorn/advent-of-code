pub fn solve(input: &str) {
    let (part1_answer, part2_answer) = puzzle(input);

    println!("Part 1: {}", part1_answer);
    println!("Part 2: {}", part2_answer);
}

fn puzzle(input: &str) -> (u16, u16) {
    let range: Vec<u32> = input.split('-').map(|s| s.parse().unwrap()).collect();
    let mut valid_passwords_1: u16 = 0;
    let mut valid_passwords_2: u16 = 0;

    // second rule: only iterate over the range
    for password_u32 in range[0]..range[1] + 1 {
        let password: String = password_u32.to_string();
        // println!("{}", password);

        // first rule: check if the password is six digits
        if password.len() != 6 {
            continue;
        }
        // println!("passed rule 1");

        let mut last_digit: char = ' ';
        let mut second_last_digit: char = ' ';
        let mut digit_groups: Vec<String> = Vec::new();
        let mut appending_digit_group: bool = false;
        let mut i: u32 = 0;
        let mut passed_rule_3: bool = false;
        let mut passed_rule_4: bool = true;
        let mut passed_rule_5: bool = true;
        for digit in password.chars() {
            if last_digit.is_whitespace() {
                // println!("is whitespace");
                last_digit = digit;
                continue;
            }

            if digit == last_digit {
                // println!("passed rule 3: {} == {}", digit, last_digit);
                passed_rule_3 = true;

                if appending_digit_group {
                    println!("appending_digit_group");

                }
            }

            if last_digit as u8 > digit as u8 {
                // println!("didnt pass rule 4: {last_digit} > {digit}");
                passed_rule_4 = false;
            }

            if second_last_digit.is_whitespace() == false {
                if last_digit == second_last_digit && digit == last_digit {
                    let mut digit_string: String = String::new();
                    digit_string.push(second_last_digit);
                    digit_string.push(last_digit);
                    digit_string.push(digit);
                    digit_groups.push(digit_string.clone());
                    appending_digit_group = true;
                    println!("found digit group: {}", digit_string);
                } 
            }

            second_last_digit = last_digit;
            last_digit = digit;
        }

        if passed_rule_3 == false || passed_rule_4 == false {
            continue;
        }

        if passed_rule_5 {
            valid_passwords_2 += 1;
        }

        valid_passwords_1 += 1;
    }

    return (valid_passwords_1, valid_passwords_2);
}
