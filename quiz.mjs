// SPDX-License-Identifier: GPL-3.0-only
// shuffle adapted from the original MIT-marked project; see ORIGINAL-MIT-NOTICE.txt.
export function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = a[i]; a[i] = a[j]; a[j] = x; } return a; }
export function grade(correct, selected) { return correct.length===selected.length && correct.every(x=>selected.includes(x)) && new Set(selected).size===selected.length; }
