pub fn solve(input: &str) {
    let part1_answer: u32 = part1(input);
    let part2_answer: u32 = part2(input);

    println!("Part 1: {}", part1_answer);
    println!("Part 2: {}", part2_answer);
}

const ADD: u32 = 1;
const MULT: u32 = 2;
const HALT: u32 = 99;

pub struct CPU {
    pc: u16,
    program: Vec<u32>,
    program_len: u32,
}

impl CPU {
    pub fn new() -> CPU {
        CPU {
            pc: 0,
            program: Vec::new(),
            program_len: 0,
        }
    }

    pub fn load(&mut self, input: &str, noun: u32, verb: u32) {
        self.pc = 0;
        self.program = input.split(",").map(|s| s.parse().unwrap()).collect();
        self.program_len = self.program.len() as u32;

        if noun != 0 && verb != 0 {
            self.program[1] = noun;
            self.program[2] = verb;
        } else if self.program.len() > 12 {
            // check if we can index to 12, so we avoid out of bounds index
            self.program[1] = 12; // 1202 program alarm
            self.program[2] = 02;
        }
    }

    fn add(&mut self) {
        let input1: u32 = self.program[self.pc as usize + 1];
        let input2: u32 = self.program[self.pc as usize + 2];
        let output: u32 = self.program[self.pc as usize + 3];

        self.program[output as usize] =
            self.program[input1 as usize] + self.program[input2 as usize];

        self.pc += 4;
    }

    fn mult(&mut self) {
        let input1: u32 = self.program[self.pc as usize + 1];
        let input2: u32 = self.program[self.pc as usize + 2];
        let output: u32 = self.program[self.pc as usize + 3];

        self.program[output as usize] =
            self.program[input1 as usize] * self.program[input2 as usize];

        self.pc += 4;
    }
}

fn part1(input: &str) -> u32 {
    let mut cpu: CPU = CPU::new();
    cpu.load(input, 0, 0);

    loop {
        let opcode: u32 = cpu.program[cpu.pc as usize];
        match opcode {
            ADD => cpu.add(),
            MULT => cpu.mult(),
            HALT => break,
            _ => cpu.pc += 1,
        }
    }

    return cpu.program[0];
}

fn part2(input: &str) -> u32 {
    let mut cpu: CPU = CPU::new();

    for noun in 0..cpu.program_len {
        for verb in 0..cpu.program_len {
            cpu.load(input, noun, verb);

            loop {
                let opcode: u32 = cpu.program[cpu.pc as usize];
                match opcode {
                    ADD => cpu.add(),
                    MULT => cpu.mult(),
                    HALT => break,
                    _ => cpu.pc += 1,
                }
            }

            if cpu.program[0] == 19690720 {
                return 100 * noun + verb;
            }
        }
    }

    return 0;
}
