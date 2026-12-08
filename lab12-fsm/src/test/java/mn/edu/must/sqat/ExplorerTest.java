package mn.edu.must.sqat;

import java.util.ArrayList;
import java.util.List;

import org.junit.jupiter.api.Test;

import static mn.edu.must.sqat.GumballMachine.State.READY;
import static mn.edu.must.sqat.GumballMachine.State.SOLD_OUT;
import static org.junit.jupiter.api.Assertions.assertEquals;

class ExplorerTest {

    @Test
    void allSequencesThroughDepthFivePreserveInvariants() {
        List<String> events = List.of("insertCoin", "ejectCoin", "turnCrank", "refill(2)");
        int checked = 0;
        int violations = 0;
        String shortest = null;

        for (int depth = 0, sequences = 1; depth <= 5; depth++, sequences *= events.size()) {
            for (int initial : new int[] {0, 1, 3}) {
                for (int sequence = 0; sequence < sequences; sequence++) {
                    GumballMachine machine = new GumballMachine(initial);
                    List<String> trace = new ArrayList<>();
                    int remaining = sequence;
                    // Each base-4 digit selects one event, including leading zeros.
                    for (int step = 0; step < depth; step++) {
                        String event = events.get(remaining % events.size());
                        remaining /= events.size();
                        trace.add(event);
                        switch (event) {
                            case "insertCoin" -> machine.insertCoin();
                            case "ejectCoin" -> machine.ejectCoin();
                            case "turnCrank" -> machine.turnCrank();
                            case "refill(2)" -> machine.refill(2);
                        }
                    }
                    checked++;
                    List<String> broken = new ArrayList<>();
                    if (machine.getGumballs() < 0) broken.add("I1");
                    if ((machine.getState() == SOLD_OUT) != (machine.getGumballs() == 0)) broken.add("I2");
                    if (machine.hasCoin() != (machine.getState() == READY)) broken.add("I3");
                    if (!broken.isEmpty()) {
                        violations++;
                        if (shortest == null) {
                            shortest = "initial=" + initial + ", sequence=" + trace + ", invariants=" + broken;
                        }
                    }
                }
            }
        }

        System.out.println("Checked sequences: " + checked);
        System.out.println("Violating sequences: " + violations);
        if (shortest != null) System.out.println("Shortest counterexample: " + shortest);
        assertEquals(4095, checked);
        assertEquals(0, violations, "Invariant violations; shortest counterexample: " + shortest);
    }
}
