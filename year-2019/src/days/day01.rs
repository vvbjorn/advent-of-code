pub fn solve(input: &str) {
    let part1_answer: u32 = part1(input);
    let part2_answer: u32 = part2(input);

    println!("Part 1: {}", part1_answer);
    println!("Part 2: {}", part2_answer);
}

fn part1(input: &str) -> u32 {
    let mut fuel_requirement: u32 = 0;

    for line in input.lines() {
        let mass: u32 = line.parse::<u32>().unwrap();
        let fuel: u32 = mass / 3 - 2;
        fuel_requirement += fuel;
    }

    return fuel_requirement;
}

fn part2(input: &str) -> u32 {
    let mut fuel_requirement: u32 = 0;

    for line in input.lines() {
        let mass: u32 = line.parse::<u32>().unwrap();
        let mut fuel: u32 = mass / 3 - 2;
        fuel_requirement += fuel;

        while fuel > 0 {
            fuel = (fuel / 3).saturating_sub(2);
            fuel_requirement += fuel;
        }
    }

    return fuel_requirement;
}
