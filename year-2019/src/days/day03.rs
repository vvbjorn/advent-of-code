use std::collections::{HashMap, HashSet};

pub fn solve(input: &str) {
    let (part1_answer, part2_answer) = puzzle(input);

    println!("Part 1: {}", part1_answer);
    println!("Part 2: {}", part2_answer);
}

fn puzzle(input: &str) -> (i32, u32) {
    let wires: Vec<&str> = input.lines().collect();
    let wire1_map: HashMap<(i32, i32), u32> = map_wire(wires[0]);
    let wire2_map: HashMap<(i32, i32), u32> = map_wire(wires[1]);

    let set1: HashSet<&(i32, i32)> = wire1_map.keys().collect();
    let set2: HashSet<&(i32, i32)> = wire2_map.keys().collect();
    let intersections: Vec<&&(i32, i32)> = set1.intersection(&set2).collect();

    let closest_dist_to_center: i32 = intersections
        .iter()
        .map(|(x, y)| x.abs() + y.abs())
        .min()
        .unwrap();

    let minimum_number_of_steps: u32 = intersections
        .iter()
        .map(|&&pos| wire1_map.get(&pos).unwrap() + wire2_map.get(&pos).unwrap())
        .min()
        .unwrap();

    return (closest_dist_to_center, minimum_number_of_steps);
}

fn map_wire(wire_map: &str) -> HashMap<(i32, i32), u32> {
    let mut map: HashMap<(i32, i32), u32> = HashMap::new();
    let mut x: i32 = 0;
    let mut y: i32 = 0;
    let mut steps: u32 = 0;

    for movement in wire_map.split(',') {
        let dir: &str = &movement[0..1];
        let dist: u32 = movement[1..].parse().unwrap();

        for _ in 0..dist {
            steps += 1;
            match dir {
                "U" => y += 1,
                "D" => y -= 1,
                "L" => x -= 1,
                "R" => x += 1,
                _ => {}
            }
            map.entry((x, y)).or_insert(steps);
        }
    }
    map
}
