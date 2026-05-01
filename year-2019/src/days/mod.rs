pub mod day01;
pub mod day02;
pub mod day03;
//pub mod day04;
pub mod day05;

pub fn run_day(day: u8, input: &str) {
    match day {
        1 => day01::solve(input),
        2 => day02::solve(input),
        3 => day03::solve(input),
        //4 => day04::solve(input),
        5 => day05::solve(input),
        _ => println!("Day {} not implemented yet!", day),
    }
}
