mod days;
use std::env;
use std::fs;

fn main() {
    let args: Vec<String> = env::args().collect();
    let mut user_input: bool = false;

    if args.len() < 2 {
        eprintln!("Usage: cargo run <day_number> [custom input file]");
        return;
    } else if args.len() == 3 {
        user_input = true;
    }

    let day_arg: &String = &args[1];
    let day: u8 = day_arg.parse().expect("Please provide a valid number");

    let file_path: String;
    if user_input {
        let input_arg: &String = &args[2];
        file_path = input_arg.to_string();
    } else {
        file_path = format!("inputs/day{:02}.txt", day);
    }

    let input: String = fs::read_to_string(&file_path).expect("Could not read the input file");

    println!("--- Day {} ---", day);
    days::run_day(day, &input.trim());
}
