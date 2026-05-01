pub fn solve(input: &str) {
    let part1_answer: u32 = part1(input);
    let part2_answer: u32 = part2(input);

    println!("Part 1: {}", part1_answer);
    println!("Part 2: {}", part2_answer);
}

const ADD: u32 = 1;
const MULT: u32 = 2;
const INPUT: u32 = 3;
const OUTPUT: u32 = 4;
const HALT: u32 = 99;

pub struct CPU {
    pc: u16,
    program: Vec<u32>,
    program_len: u32,
}

struct Instruction {
    opcode: u32,
    mode_c: u32,
    mode_b: u32,
    mode_a: u32,
}

impl Instruction {
    fn from_u32(n: u32) -> Self {
        Self {
            opcode: n % 100,
            mode_c: (n / 100) % 10,
            mode_b: (n / 1000) % 10,
            mode_a: (n / 10000) % 10,
        }
    }
}

impl CPU {
    pub fn new() -> CPU {
        CPU {
            pc: 0,
            program: Vec::new(),
            program_len: 0,
        }
    }

    fn load(&mut self, input: &str) {
        self.pc = 0;
        self.program = input.split(",").map(|s| s.parse().unwrap()).collect();
        self.program_len = self.program.len() as u32;

        if self.program.len() > 12 {
            // check if we can index to 12, so we avoid an out of bounds index
            self.program[1] = 12; // 1202 program alarm
            self.program[2] = 02;
        }
    }

    fn load_gravity_assist(&mut self, input: &str, noun: u32, verb: u32) {
        self.pc = 0;
        self.program = input.split(",").map(|s| s.parse().unwrap()).collect();
        self.program_len = self.program.len() as u32;

        if noun != 0 && verb != 0 {
            self.program[1] = noun;
            self.program[2] = verb;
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

    fn input(&mut self) {
        let position: u32 = self.program[self.pc as usize + 1];

        self.program[position as usize] = 1;

        self.pc += 1;
    }

    fn output(&mut self) {
        let position: u32 = self.program[self.pc as usize + 1];

        self.program[position as usize] = 1;

        self.pc += 1;
    }
}

fn part1(input: &str) -> u32 {
    let mut cpu: CPU = CPU::new();
    cpu.load(input);

    loop {
        let instr: Instruction = Instruction::from_u32(cpu.program[cpu.pc as usize]);
        match instr.opcode {
            ADD => cpu.add(),
            MULT => cpu.mult(),
            INPUT => cpu.input(),
            OUTPUT => cpu.output(),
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
            cpu.load_gravity_assist(input, noun, verb);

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
