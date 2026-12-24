// What each part is, where it was read from, and what is ours.
const A171 = 'Babbage’s drawing A/171, traced twice, separately';
export const PARTS = {
 l: ['Receiving wheel', 'Holds one digit of the running total. Forty teeth, four runs of 0 to 9.', A171, 'The digits’ lettering and starting place are ours.'],
 g: ['Giving wheel', 'Holds one digit of the number being added. It runs back to zero, and is then restored.', A171, 'Mirrored, as the Science Museum did. As drawn, the wheels jam.'],
 s: ['Sector', 'A piece of gear that passes each step from the right wheel to the left one, then puts the right one back.', A171, 'We take 0.12 mm off each tooth. As drawn, the teeth have no clearance.'],
 lever: ['Carry lever', 'Set by a nib when its wheel passes 9 to 0. If set, the carry arm pushes it, and it moves the next wheel on by one.', A171, 'Some heights are ours.'],
 arm: ['Carry arm', 'Sweeps round and pushes any lever that has been set. Each arm follows the one below by 22.5 degrees.', A171, 'Its starting angle is set to match the museum’s chart.'],
 detent: ['Latch', 'Rocks in and out of the lever’s notches, so the lever stays where it was put.', A171, 'The spring is a rule, not a force.'],
 support: ['Latch support', 'Carries the latch and turns with the lever’s shaft.', A171, ''],
 lock_l: ['Left lock', 'A long wedge that slides between the teeth and centres every wheel.', A171, 'Its height and travel are ours.'], lock_g: ['Right lock', 'A long wedge that slides between the teeth and centres every wheel.', A171, 'Its height and travel are ours.'],
 drive_g: ['Drive arms', 'Turn the right-hand wheels back to zero.', A171, ''], drive_l: ['Left drive arms', 'Idle here. They would pass the total on to a further column.', A171, ''],
 restorer: ['Restoring arms', 'Bring the sectors home, which puts the right-hand number back.', A171, ''],
 reset_stops: ['Reset stops', 'Hold the levers back while their shaft turns, which clears the carries.', A171, ''], sector_stop: ['Sector stop', 'Where the sectors come to rest.', A171, 'Its height is ours.'],
 comb_l: ['Guide post', 'Keeps the wheels at their heights.', A171, 'Its height is ours.'], comb_g: ['Guide post', 'Keeps the wheels at their heights.', A171, 'Its height is ours.'],
 zero_l: ['Zero stop', 'Marks the wheel’s zero.', A171, ''], zero_g: ['Zero stop', 'Marks the wheel’s zero.', A171, ''],
 warning_shaft: ['Lever shaft', 'Lifts, drops and turns the carry levers.', A171, ''], carry_shaft: ['Carry shaft', 'Turns the carry arms.', A171, ''],
};
