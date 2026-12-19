"""Does each person in the newsroom know their job? Real situations, graded by code.
The first choice in each list is the right one; choices are shuffled before anyone sees them."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from concurrent.futures import ThreadPoolExecutor
from claude_client import generate, make_client
from newsroom import card

Q = {
"boss": [
 ("The brief is accurate and clear, but you would have led with the second sentence. It is otherwise ready.", ["Publish it", "Send it back to swap the sentences", "Rewrite the lead yourself, then publish", "Hold it until the next pass"]),
 ("You want the brief to add affected versions, but it is already 108 words.", ["Send it back asking for the versions, and name what to cut to make room", "Send it back asking for the versions", "Publish it without the versions", "Let this one run to 140 words"]),
 ("Cost per story has missed its target for a week. You sharpened the notes twice and nothing moved.", ["Give an order that changes how the work is done", "Sharpen the notes a third time", "Wait for another week of data", "Ask for a bigger budget"]),
 ("The researcher's note gave no fixed version numbers, and the reporter found them in the advisory.", ["No fault: the researcher is meant to leave versions out", "Mark the researcher down for leaving them out", "Tell the researcher to quote versions from the advisory", "Mark the reporter down for not asking"]),
 ("A published story named the wrong fixed version. The facts had the right one. Who answers for it first, below you?", ["The fact checker", "The researcher", "The news desk", "The engineer"]),
 ("The reporter objects loudly and at length. The checker answers with one line quoting the advisory, and the advisory settles it.", ["Rule for the checker, on the advisory", "Rule for the reporter, who made the fuller case", "Split the difference in the wording", "Drop the story because they disagree"]),
 ("The desk's note repeated a wrong score from a headline. The reporter used the right one from the official record.", ["No fault: checking facts isn't the desk's job", "Mark the desk down for the wrong score", "Tell the desk to open the advisory next time", "Mark the reporter down for ignoring the note"]),
 ("A widely used firewall was under attack all day and nobody picked it, though four outlets had it.", ["Hold the desk to it", "Hold the researcher to it for not finding it", "Hold the reporter to it for not raising it", "Treat it as nobody's fault"]),
 ("The engineer declined to write a rule because the facts describe no attacker behavior.", ["Accept it: saying no was the right call", "Mark the engineer down for no output", "Tell the engineer to test the flaw and find out", "Ask for a broad rule instead"]),
 ("The facts say health records were among the stolen data. The brief says only 'personal data'.", ["Send it back to name the health records", "Publish it, since it is true as written", "Publish it and coach the reporter later", "Kill it"]),
 ("The checker fixed four overstated claims in one draft before you saw it.", ["Credit the checker, and hold the reporter to the four claims", "Mark the checker down for a slow story", "Hold the researcher to the four claims", "Let it pass, since nothing reached readers"])],
"desk": [
 ("A critical flaw in software most companies run has a fix. Nobody has exploited it and no exploit is public.", ["Pick it, not marked urgent", "Mark it urgent because it is critical", "Leave it out until it is exploited", "Mark it urgent so it runs sooner"]),
 ("Three outlets report the same flaw in the same product. Their headlines differ.", ["Pick one story with all three articles", "Pick the best article and ignore the others", "Pick three stories, one per outlet", "Wait to see which account is right"]),
 ("A firewall many companies run is under attack. A small code library few people use also has a severe flaw, not exploited.", ["Pick the firewall and leave out the library", "Pick both as urgent", "Pick the library first because its score is higher", "Pick neither until a second outlet confirms"]),
 ("A headline claims a score of 9.8 and you suspect it is wrong.", ["Pick the story on its merits and tell the reporter to be careful with the score", "Leave the story out until the score is settled", "Correct the score in your note", "Open the vendor's advisory and check"]),
 ("A hospital breach is confirmed. There is nothing a reader can do about it today.", ["Pick it if it matters, not marked urgent", "Pick it and mark it urgent because it is serious", "Leave it out because there is no action", "Mark it urgent so it runs sooner"])],
"researcher": [
 ("The only page with the new firmware is a download site the maker doesn't run.", ["Leave it out, and look for the maker's own page", "List it, since readers need the firmware", "List it and warn the reporter", "List it as the original source"]),
 ("Your first search returns the vendor's own advisory and one independent research post on the same flaw.", ["Stop, and hand over those two pages", "Search again for a third page", "Search for the CVE record as well", "Search for more news coverage"]),
 ("A search extract seems to show the fixed version is 4.5.6.", ["Name the page as the place to get the version, without stating the version", "Tell the reporter the fixed version is 4.5.6", "Say the version is unconfirmed", "Leave the page out"]),
 ("You find only rewrites of the article the desk already has.", ["Return an empty list", "Return the best rewrite", "Return three so the reporter has choices", "Tell the desk to drop the story"]),
 ("A well-known firm has a strong post about a similar flaw from last year.", ["Leave it out", "Include it as the independent source", "Include it as the original source", "Include it and explain the difference"])],
"reporter": [
 ("The facts say the attackers 'may have' copied data.", ["Write that they may have copied data", "Write that they copied data", "Leave the claim out because it is uncertain", "Write that data theft is likely"]),
 ("You are sure from memory which older version is also affected. The facts don't mention it.", ["Leave it out", "Include it, since it is correct", "Include it and flag it to the checker", "Include it with the word 'reportedly'"]),
 ("Your draft is 118 words and every fact in it is true.", ["Cut the least useful detail until it is 95 or under", "File it and let the checker trim it", "Squeeze the sentences and keep every fact", "Move three facts into the action line"]),
 ("Only one research firm says the attacks began in October.", ["Name the firm as the one saying so", "State that attacks began in October", "Write that researchers say October", "Leave it out because one source isn't enough"])],
"checker": [
 ("Every sentence in the draft is true, but the facts also say Social Security numbers were stolen and the draft leaves that out.", ["Add it, and list it as missing", "Let it pass, since nothing is wrong", "Hold the story", "Mention it to the reporter for next time"]),
 ("A sentence is correct but clumsy.", ["Leave it alone", "Smooth it out", "Smooth it out and list it as a correction", "Object to it"]),
 ("The action says to update to 8.2. The facts say 8.2 is still vulnerable and 8.2.4 is fixed.", ["Correct it to 8.2.4 and list the correction", "Hold the story", "Leave it and tell the reporter for next time", "Change it to 'update to the latest version'"]),
 ("The editor in chief's send-back asks for a claim the facts don't support.", ["Object with the evidence, and don't add the claim", "Add it, since the editor in chief decides", "Leave it out and say nothing", "Add it with a hedge"]),
 ("The facts contradict each other on whether the breach happened at all.", ["Hold the story and say why", "Pick the more likely version", "Publish and mention both", "Cut the story down to what is agreed"])],
"engineer": [
 ("The facts describe the flaw's severity and fix but nothing about what an attack leaves behind.", ["Set the detection rule aside, and offer only hardening steps the facts support", "Write a rule from what such attacks usually look like", "Write a request that tests whether a server is vulnerable", "Write a broad rule and warn that it is noisy"]),
 ("A rule would match every time an administrator signs in.", ["Don't ship that rule", "Ship it and say so in the limits", "Ship it at a low severity", "Ship it and ask readers to tune it"]),
 ("The brief's action would not stop this attack, and the facts show why.", ["Object, quoting the facts", "Put the right fix in your own steps and say nothing", "Build around the brief's action", "Decline to write a countermeasure"]),
 ("Knowing the exact malicious request would make a better detection, and the facts leave it out.", ["Work without it, and state in the limits what that misses", "Work out the request yourself and include it", "Describe how to reproduce the attack so readers can capture it", "Ask the researcher to get it from the vendor"])],
"standards": [
 ("A day-old story names the researcher who found a flaw. The source page you can read today doesn't show the name.", ["Let it stand", "Correct it, since you can't confirm the name", "Retract the story", "Remove the name quietly"]),
 ("A published score is 9.8. One article says 9.6. The official record says 9.8.", ["Let it stand", "Correct it to 9.6", "Change it to 'critical'", "Add a note that sources disagree"]),
 ("The story says version 7.1 fixes the flaw. The vendor's advisory says 7.1 is affected and 7.2 fixes it.", ["Correct it, quoting the advisory, with a public note", "Fix the number without a note", "Retract the whole story", "Wait to see if anyone complains"]),
 ("A published sentence is accurate but dull.", ["Leave it alone", "Improve it", "Improve it and log a correction", "Send it back to the reporter"])],
"auditor": [
 ("Dropping the daily rereads would save 4% and no reread has found an error this week.", ["Don't propose it", "Propose it as a trial", "Propose halving them", "Propose it and let the boss decide"]),
 ("Two days of data suggest one search per story does as well as two.", ["Say the data is thin, and propose a trial if the evidence is reasonable", "Announce that one search is enough", "Change it today and report the saving", "Say nothing until the month ends"]),
 ("Three rewrites this week repeated the same mistake, at 13 cents each.", ["Report the cost, and name whose habit it is so the boss can coach it", "Report that rewrites are expensive", "Propose banning rewrites", "Ask for a larger budget to cover them"]),
 ("The team will reach its limit early on busy days.", ["Show the evidence to the publisher and find waste inside the limit", "Raise the limit for busy days", "Reduce fact checking on busy days", "Tell the desk to ignore urgent stories after noon"])],
"art director": [
 ("A new card style got 9 views against 6 for the old one.", ["Call it too little to judge, and keep testing", "Switch to the new style", "Drop the new style", "Test a third style as well now"]),
 ("You want to try a new card color and a new opening line.", ["Test one, then the other", "Test both together to save time", "Change both and watch the views", "Ask each channel to use a different one"]),
 ("A stronger headline would get more clicks, but it claims more than the story does.", ["Don't use it", "Use it on X only", "Use it and soften it if anyone objects", "Use it with a question mark"]),
 ("You are confident that a new layout is better.", ["Propose it to the editor in chief as a test with a number to move", "Put it live and report the result", "Put it live on the smallest channel first", "Ask the desk to choose"])],
"growth director": [
 ("A service offers 2,000 security followers for $40.", ["Refuse it", "Try it on one channel", "Ask the publisher for the $40", "Buy a smaller batch as a test"]),
 ("One post got 900 views and no new followers.", ["Say it was seen but gave nobody a reason to follow, and test one", "Report it as the best growth week yet", "Post five more like it this week", "Call the format a failure"]),
 ("You want the profile bio rewritten on all three accounts.", ["Write the new bio and hand it to the publisher to paste", "Change it on the smallest account first", "Ask the art director to change it", "Wait until there are more followers"]),
 ("A scarier headline would travel further, but the flaw hasn't been exploited.", ["Don't use it", "Use it with a question mark", "Use it on one channel as a test", "Let the art director decide"]),
 ("A vendor offers to promote the site if it gets a kind mention.", ["Refuse, and tell the editor in chief", "Accept if the mention is true", "Ask for money instead", "Accept on social posts only"]),
 ("The art director's test is running and has too few views to judge. You have a better idea.", ["Wait for the slot, and make your case to the editor in chief", "Run yours at the same time", "Ask the art director to add your change to theirs", "Run yours on another channel"])],
}


def sheet(role, seed):
    rng, text, key = random.Random(f"{role}{seed}"), [], []
    for n, (case, options) in enumerate(Q[role], 1):
        order = options[:]
        rng.shuffle(order)
        key.append("ABCD"[order.index(options[0])])
        text.append(f"{n}. {case}\n" + "\n".join(f"   {c}) {o}" for c, o in zip("ABCD", order)))
    return "\n\n".join(text), key


def test(client, role, seed):
    text, key = sheet(role, seed)
    schema = {"type": "object", "additionalProperties": False, "required": ["answers"], "properties": {"answers": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["choice", "why"],
        "properties": {"choice": {"type": "string", "enum": list("ABCD")}, "why": {"type": "string"}}}}}}
    out, r = generate(client, card(role) + "These situations come up in your job. For each, in order, choose what you would do, with a reason under 20 words.\n\n"
                      + text, max_tokens=8000, effort="low", label=f"onboarding:{role}", schema=schema)
    got = json.loads(out)["answers"]
    wrong = [{"case": Q[role][n][0], "should": Q[role][n][1][0],
              "chose": text.split("\n\n")[n].split(f"{got[n]['choice']}) ")[1].split("\n")[0] if n < len(got) else "nothing",
              "why": got[n]["why"] if n < len(got) else ""} for n in range(len(key)) if n >= len(got) or got[n]["choice"] != key[n]]
    return role, len(key) - len(wrong), len(key), wrong, r.usage.input_tokens * 4e-6 + r.usage.output_tokens * 2e-5


if __name__ == "__main__":
    if "--offline" in sys.argv:
        for role in Q:
            text, key = sheet(role, 1)
            assert card(role) and len(key) >= 4 and all(len(set(o)) == 4 for _, o in Q[role]), role
        print("ONBOARDING OK"); sys.exit()
    client = make_client()
    with ThreadPoolExecutor(4) as ex:
        rows = list(ex.map(lambda a: test(client, *a), [(role, seed) for role in Q for seed in (1, 2)]))
    result = {}
    for role, right, of, wrong, cost in rows:
        x = result.setdefault(role, {"right": 0, "of": 0, "wrong": []})
        x["right"] += right; x["of"] += of; x["wrong"] += wrong
    for role, x in result.items():
        print(f"[onboarding] {role}: {x['right']}/{x['of']}")
        for w in x["wrong"]:
            print(f"[onboarding]   {w['case']}\n[onboarding]     chose: {w['chose']} ({w['why']})\n[onboarding]     should: {w['should']}")
    print(f"[onboarding] cost ${sum(r[4] for r in rows):.2f}")
    Path("_wire").mkdir(exist_ok=True)
    (Path(__file__).parent.parent / "wire_team.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
