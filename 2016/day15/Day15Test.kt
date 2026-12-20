package aoc2016.day15

import org.junit.Assert
import org.junit.Test

class Day15Test {

    @Test
    fun solveDay15ExamplePart1() {

        val discs: List<Disc> = listOf(
                // Disc #1 has 5 positions; at time=0, it is at position 4.
                Disc(1, 5, 4),
                // Disc #2 has 2 positions; at time=0, it is at position 1.
                Disc(2, 2, 1)
        )

        val result = solve(discs, 0)
        Assert.assertEquals(5, result)
    }

    @Test
    fun solveDay15Part1() {
        val discs = readDiscs("main/aoc2016/day15/input.txt")

        val result = solve(discs, 0)
        Assert.assertEquals(121834, result)
    }

    @Test
    fun solveDay15Part2() {
        // the puzzle adds a disc with 11 positions, starting at position 0, below the others
        val discs = readDiscs("main/aoc2016/day15/input.txt") + Disc(7, 11, 0)

        val result = solve(discs, 0)
        Assert.assertEquals(3208099, result)
    }
}
