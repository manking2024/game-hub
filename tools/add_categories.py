#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
add_categories.py — Build six category landing pages' editorial content into
data/games.json under the top-level `categories` key.

Why: one category page can rank for a whole family of queries ("free puzzle
games", "browser arcade games no download"), which 62 thin game pages cannot.
Each landing page aggregates all games of its raw categories and adds original
editorial copy.

Content policy (strict, same as the deepen scripts):
  * Every game claim comes from the GameMonetize feed summary already stored in
    games.json.
  * No invented player counts, level counts, ratings, prices or download sizes.
  * Genre guidance is reasoning about how these games play, never fabricated stats.

Usage: python tools/add_categories.py
Then:  python tools/gen_site.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "games.json")
DATE = "2026-11-22"


CATEGORIES = [
    # ------------------------------------------------------------------ puzzle
    {
        "slug": "puzzle-games",
        "name": "Puzzle Games",
        "h1": "Free Puzzle Games",
        "title": "Free Puzzle Games — 14 Browser Puzzles You Can Play Right Now",
        "description": (
            "Play 14 free puzzle games in your browser: block-pushing, word grouping, "
            "match puzzles, mazes and physics builders. No download, no sign-up."
        ),
        "lead": (
            "Fourteen free puzzle games, all playable in the browser without a download or an "
            "account. The collection spans five distinct puzzle families — block pushing, word "
            "grouping, match-and-clear, maze routing and physics building — so the right pick "
            "depends less on taste in puzzles and more on how you like to think."
        ),
        "include": ["puzzle"],
        "sections": [
            {
                "h2": "What Kinds of Puzzle Games Are in This Collection?",
                "body": (
                    "Fourteen titles is enough variety that they stop being one genre. They fall "
                    "into five families, and knowing which one you are in the mood for is the "
                    "fastest way to pick.\n\n"
                    "| Family | What you actually do | Examples here |\n"
                    "| --- | --- | --- |\n"
                    "| Block pushing | Shove objects to targets without wedging them | Chubby Finn, Box Press Puzzle |\n"
                    "| Word grouping | Find four related words before the clock | Unite Words |\n"
                    "| Match and clear | Collect or chain identical pieces | Candy Shop: 3D Match Puzzle, Blasties, Slime Buffet, Ants Clear All |\n"
                    "| Maze and route | Find a path around moving hazards | Worm Path, Maze Evolution HTML, Snake Way |\n"
                    "| Physics building | Draw or place structures so a ball reaches a goal | Draw the RailBall Physics |\n\n"
                    "Two titles sit outside those neat boxes and are worth naming separately. "
                    "Museum Night Shift is a turn-based stealth puzzle: a thief reacts to every step "
                    "you take, so the board is a chase rather than a static layout. Elemental "
                    "Challenge is an assembly puzzle where you combine elemental pieces into complete "
                    "elements. SpinWhisker is a platform puzzle about a cat working through a "
                    "portal world.\n\n"
                    "The practical takeaway: if you want to feel clever in ten minutes, start with "
                    "the block-pushing pair. If you want to switch off and match colours, the "
                    "match-and-clear group is the gentler option."
                ),
            },
            {
                "h2": "Which Free Puzzle Game Should You Start With?",
                "body": (
                    "Pick by the kind of thinking you want, not by which thumbnail looks nicest.\n\n"
                    "- **You like planning several moves ahead.** Chubby Finn and Box Press Puzzle "
                    "are both about ordering: every object can be pushed but never pulled, so a "
                    "move you cannot undo is a move you had to plan. Box Press Puzzle is the more "
                    "mechanical of the two — pistons replace a walking character.\n"
                    "- **You like language more than space.** Unite Words asks you to spot which "
                    "four words share a category, with a timer running and a hint system if a "
                    "connection refuses to surface.\n"
                    "- **You want low-pressure clicking.** Candy Shop: 3D Match Puzzle sets "
                    "collection targets per level and has you tapping three identical candies. "
                    "Blasties is a chain-building shooter; Slime Buffet spreads the same idea "
                    "across 100 candy-mosaic levels.\n"
                    "- **You want a maze with teeth.** Maze Evolution HTML brings back a classic "
                    "Flash-era design with rotating barriers, cannons and hidden traps across 28 "
                    "mazes. Worm Path and Snake Way are the tighter, more modern equivalents.\n"
                    "- **You want to build something.** Draw the RailBall Physics lets you draw "
                    "rails and place springs, accelerators and bumpers, then watch physics decide "
                    "whether your idea worked.\n\n"
                    "If none of that narrows it down, the honest answer is that Chubby Finn is the "
                    "friendliest entry point and Museum Night Shift is the most unusual one."
                ),
            },
            {
                "h2": "Do These Puzzle Games Need a Download or an Account?",
                "body": (
                    "No. Every title in this collection runs inside the page through a third-party "
                    "embedded player, which means no installer, no store page, no login and no "
                    "payment. A modern browser is the only requirement.\n\n"
                    "That has one consequence worth knowing before you start: the games live in a "
                    "frame served by an external platform, so an occasional failed load is a "
                    "connection or frame issue rather than a fault in the game. A page refresh is "
                    "the standard fix.\n\n"
                    "Progress handling varies by title. Browser games of this type usually keep "
                    "state in local storage rather than on a server, because there is no account to "
                    "attach it to. In practice that means closing the tab often keeps your place, "
                    "but clearing site data resets it. If you are mid-solve on a long maze, finish "
                    "the level before you tidy your browser."
                ),
            },
            {
                "h2": "Why Do Browser Puzzles Suit Short Sessions?",
                "body": (
                    "Puzzle design has a property that most other genres do not: the cost of "
                    "stopping is near zero. You are not holding a position, waiting out a timer or "
                    "protecting a streak. You are looking at a board.\n\n"
                    "Three things follow from that:\n\n"
                    "- **Restarting is cheap.** A wrong push on a block-pushing board costs a reset "
                    "of seconds, not a lost run. That is why these games can afford to be hard early.\n"
                    "- **No warm-up needed.** You do not need twenty minutes of reflexes to "
                    "re-enter a puzzle. You need to read the board.\n"
                    "- **The thinking happens before the input.** In a good puzzle the click is the "
                    "least interesting part. That makes them comfortable to play with something else "
                    "going on in the room, unlike reaction games.\n\n"
                    "The trade-off is obvious too: puzzles rarely deliver the adrenaline spike that "
                    "arcade games do. If you want that, the arcade collection is the better stop. "
                    "If you want something to think about while a download runs, this is the right "
                    "shelf."
                ),
            },
            {
                "h2": "Are These Puzzle Games Suitable for Kids?",
                "body": (
                    "Mostly yes, with a caveat that applies to any embedded game library. The "
                    "puzzle collection is built on abstract logic — shapes, colours, words, mazes — "
                    "rather than combat or scary imagery. Chubby Finn, Candy Shop, Slime Buffet, "
                    "Ants Clear All and Snake Way are the easiest recommendations for younger "
                    "players because the goals are visible and the failure state is a soft reset.\n\n"
                    "Two exceptions deserve a glance before handing over a tablet. SpinWhisker "
                    "frames its puzzle around a lost cat in another dimension, and Museum Night "
                    "Shift is themed around a thief and security gates — neither is violent, but "
                    "both are more atmospheric than the rest of the shelf.\n\n"
                    "The other caveat is ads. These games are free because a partner ad network "
                    "supports them, so ads appear on the page around the game. That is a "
                    "supervision question rather than a content question, and it is the same for "
                    "every title in the collection."
                ),
            },
        ],
        "faq": [
            {"q": "Are these puzzle games free to play?",
             "a": "Yes. All 14 titles are free in the browser with no download, no account and no "
                  "payment. Ads on the page are what keep them free."},
            {"q": "Do I need to install anything to play?",
             "a": "No. Each game runs in an embedded player inside the page. A modern browser is the "
                  "only requirement, and a failed frame load is fixed by refreshing."},
            {"q": "Which puzzle game is best for a beginner?",
             "a": "Chubby Finn is the friendliest start — the goal is visible, the grid is small and a "
                  "wrong push costs a reset rather than a lost run. Move to Box Press Puzzle when you "
                  "want the same logic without a character."},
            {"q": "What is the difference between Chubby Finn and Box Press Puzzle?",
             "a": "Both are block-pushing puzzles where you push but never pull. Chubby Finn has you "
                  "walk a seal around the grid; Box Press Puzzle removes the character and has you "
                  "fire pistons to shove cubes one cell at a time."},
            {"q": "Is Unite Words a word game or a puzzle?",
             "a": "Both. You group four related words into a row before the timer runs out, so it "
                  "combines vocabulary recognition with the ordering pressure of a puzzle."},
            {"q": "Do these games work on phones and tablets?",
             "a": "Most do, since the controls are click or tap. Individual titles vary — check the "
                  "game page for that title's controls before assuming touch support."},
            {"q": "Will my puzzle progress be saved?",
             "a": "These games have no account system, so progress is kept locally in the browser. "
                  "Closing the tab usually keeps your place; clearing site data resets it."},
            {"q": "Are these games good for kids?",
             "a": "The collection is built on logic rather than combat, and the gentlest picks are "
                  "Chubby Finn, Candy Shop, Slime Buffet, Ants Clear All and Snake Way. Ads appear "
                  "around the games, so adult supervision is sensible."},
        ],
    },

    # ------------------------------------------------------------------- arcade
    {
        "slug": "arcade-games",
        "name": "Arcade Games",
        "h1": "Free Arcade Games",
        "title": "Free Arcade Games — 20 Fast Browser Titles, No Download",
        "description": (
            "Play 20 free arcade and action games in your browser: one-button hoppers, "
            "physics smashers, tower defense and reaction runs. No download, no sign-up."
        ),
        "lead": (
            "Twenty free arcade and action games that load in seconds and end in seconds. This "
            "shelf is the opposite of the puzzle collection: it is built on reflexes, timing and "
            "restarting immediately. If you want a run you can finish in the time it takes to "
            "drink a coffee, start here."
        ),
        "include": ["arcade", "hypercasual", "action", "stickman"],
        "sections": [
            {
                "h2": "What Counts as an Arcade Game Here?",
                "body": (
                    "The 20 titles on this shelf share one trait: a session is short and the fail "
                    "state is immediate. Beyond that they split into four families, which matters "
                    "because they scratch different itches.\n\n"
                    "| Family | What you do | Examples here |\n"
                    "| --- | --- | --- |\n"
                    "| Reaction runners | Thread a moving object past hazards | Geometry Vibes, Geometry Vibes X Ball, MarbleMaze |\n"
                    "| Physics smashers | Launch something into a structure and watch it break | Crash Tower 3D |\n"
                    "| Wave defenders | Place or position defences against incoming enemies | Tower Siege, YAOGUARD, Halloween Survivor, Archer Clash |\n"
                    "| Earn-and-build loops | Collect, upgrade, expand | Wood Builder Tycoon, Town Builder Inc., Break a Lucky Egg Brainrots |\n\n"
                    "A few titles sit between families and are worth calling out. Ricochet Paint Aim "
                    "is a bounce-puzzle dressed as an arcade shooter — you calculate angles rather "
                    "than track targets. Ragdoll Teleport Arena adds a real twist: you fire, then tap "
                    "again mid-flight to teleport to where the projectile is. Summer Rider 3D takes "
                    "the endless-runner shape and puts it on water.\n\n"
                    "The practical split is simple. Reaction runners test your eyes. Physics "
                    "smashers reward patience between launches. Wave defenders are about placement "
                    "under pressure. And the earn-and-build group is closer to a slow burn than a "
                    "reflex test."
                ),
            },
            {
                "h2": "One-Button or Full Controls — Which Is Easier?",
                "body": (
                    "One-button is not automatically easier. It removes decisions and concentrates "
                    "the whole game into timing, which makes it punishing in a very specific way.\n\n"
                    "- **One-button.** Geometry Vibes X Ball is hold-to-rise, release-to-dive. "
                    "Snake Block Rush is a single-input snake. These games have almost no learning "
                    "curve on the input side — you understand the control in two seconds and then "
                    "spend the rest of the session learning the level.\n"
                    "- **Two-to-four inputs.** Snow Rush 3D, Ragdoll Rush 3D: Sky Race and MarbleMaze "
                    "ask for steering plus one action. More to coordinate, but also more room to "
                    "recover from a mistake.\n"
                    "- **Placement-based.** Tower Siege hands you four shapes between waves and a "
                    "short window to position them. There is no reflex test at all — the pressure is "
                    "the timer on your decision.\n\n"
                    "If you are on a laptop trackpad rather than a mouse, favour the one-button "
                    "titles. Precision aiming on a trackpad is where most of these sessions die."
                ),
            },
            {
                "h2": "Endless Runs or Level-Based: Which Suits You Better?",
                "body": (
                    "The difference sounds technical and is not. It changes what a session feels like.\n\n"
                    "**Endless.** Geometry Vibes, MarbleMaze, Drifty-style runners and Snake Block "
                    "Rush keep going until you fail. Your score is a distance, and the only question "
                    "is how far you got. Endless games are excellent for a two-minute break and "
                    "miserable if you want closure, because there is no moment where you are done.\n\n"
                    "**Level-based.** Maze Evolution-style designs, Crash Tower 3D and Extreme Quad "
                    "Bike Racing give you a finish line. You either clear the stage or you do not, "
                    "and progress is countable. These sessions end cleanly, which makes them easier "
                    "to fit into a schedule.\n\n"
                    "**Wave-based.** Tower Siege, YAOGUARD and Halloween Survivor sit in the middle: "
                    "each wave is a unit of progress, but the run keeps going until your defence "
                    "folds. Good for players who want a build to develop rather than a distance to "
                    "extend.\n\n"
                    "A rough rule: choose endless when you have three minutes, level-based when you "
                    "have twenty and want to reach something, wave-based when you want to think "
                    "about a build."
                ),
            },
            {
                "h2": "How Do You Actually Get Better at Reaction Games?",
                "body": (
                    "Reaction games are mostly learned, not innate. The players who look talented are "
                    "usually reading the screen earlier. Four habits that work across this shelf:\n\n"
                    "- **Watch the far edge, not your character.** In Geometry Vibes, Geometry Vibes "
                    "X Ball and MarbleMaze, hazards enter from ahead. Staring at the object you "
                    "control tells you what already happened; staring a screen-length ahead tells you "
                    "what is coming.\n"
                    "- **Learn one obstacle at a time.** Most of these games repeat a small set of "
                    "hazard types with escalating speed. Naming them — spinner, blade, gap, trap — "
                    "converts a blur into a checklist.\n"
                    "- **Do not chase a high score on a bad run.** In endless titles the first ten "
                    "seconds predict the whole attempt. Restarting early is faster progress than "
                    "grinding out a doomed run.\n"
                    "- **Prefer pattern over reaction where it exists.** Ricochet Paint Aim and "
                    "Ragdoll Teleport Arena both reward planning a bounce or a teleport target "
                    "before firing. Once you see those as aiming problems rather than reflex "
                    "problems, your success rate jumps.\n\n"
                    "The honest limit: no advice replaces a few dozen attempts. These games are "
                    "designed so that repetition is the tutorial."
                ),
            },
            {
                "h2": "Do Arcade Games Work on Phones and Tablets?",
                "body": (
                    "Generally yes — and unlike the puzzle shelf, arcade games are a natural fit for "
                    "touch because the input is usually a tap or a short hold. Geometry Vibes X Ball "
                    "in particular is hold-and-release, which maps cleanly onto a finger.\n\n"
                    "Two practical notes. First, precision aiming titles — sniper-style or "
                    "fine-bounce games — are noticeably harder on a small touchscreen than with a "
                    "mouse, so if a game has an aiming step, desktop is the better first experience. "
                    "Second, embedded browser games are exposed to the same frame failures as any "
                    "third-party player; if a title will not load, refresh before assuming it is "
                    "broken.\n\n"
                    "There is no account and no purchase anywhere on this shelf, so trying a title "
                    "on one device and finishing on another costs nothing except the progress you "
                    "did not save."
                ),
            },
        ],
        "faq": [
            {"q": "Are these arcade games free?",
             "a": "Yes. All 20 titles are free to play in the browser with no download, no account "
                  "and no in-app payment."},
            {"q": "Which arcade game should I try first?",
             "a": "Geometry Vibes X Ball is the cleanest introduction: one button, immediate feedback "
                  "and a session you can end at any time. Crash Tower 3D is the better pick if you "
                  "prefer destruction to precision."},
            {"q": "What is the difference between Geometry Vibes and Geometry Vibes X Ball?",
             "a": "Both are reaction-based arcade games where you keep a shape on a route. X Ball is "
                  "a one-button hopper — hold to fly up, release to dive — while Geometry Vibes is "
                  "about avoiding waves of obstacles, traps and spikes."},
            {"q": "Do I need a keyboard to play these?",
             "a": "Not for most of them. Many titles use a single click or tap. Steering-based games "
                  "and anything with aiming are easier with a mouse, and a few support keyboard "
                  "input for two-player local play."},
            {"q": "Can two people play on one device?",
             "a": "Some titles support local two-player — Snow Rush 3D is playable in 1 and 2 player "
                  "mode, and Geometry Vibes X Ball supports 1–4 player races on one keyboard. Check "
                  "the individual game page, since most are single-player."},
            {"q": "Are these games suitable for children?",
             "a": "Arcade titles here are mostly abstract shapes and physics rather than realistic "
                  "violence, but Halloween Survivor and YAOGUARD use fantasy combat and monster "
                  "themes. Parents should glance at the game page first."},
            {"q": "Why does a game sometimes show a loading error?",
             "a": "Games are served by a third-party platform in an embedded frame. A stale or "
                  "blocked frame can fail to appear; refreshing the page resolves most cases."},
            {"q": "Do arcade games save my score or progress?",
             "a": "There is no account system, so anything saved lives in local browser storage for "
                  "that game. Clearing site data removes it."},
        ],
    },

    # ------------------------------------------------------------------- racing
    {
        "slug": "racing-games",
        "name": "Racing Games",
        "h1": "Free Racing & Driving Games",
        "title": "Free Racing & Driving Games — 8 Browser Titles, No Download",
        "description": (
            "Play 8 free racing and driving games in your browser: stunt tracks, off-road "
            "crawling, truck and bus simulators, drift runs and delivery routes."
        ),
        "lead": (
            "Eight free driving games, split between two very different ideas of what driving "
            "means. Half of them want you to launch a car off a ramp and land it; the other half "
            "want you to stay on the road at a sensible speed. Knowing which camp you are in "
            "saves you from picking wrong."
        ),
        "include": ["racing"],
        "sections": [
            {
                "h2": "What Kinds of Driving Games Are These?",
                "body": (
                    "The shelf divides cleanly into stunt drivers, road simulators and arcade "
                    "chasers. They do not overlap much.\n\n"
                    "| Type | The actual goal | Examples here |\n"
                    "| --- | --- | --- |\n"
                    "| Stunt driving | Clear ramps, sky tracks and traps without falling | Impossible Car Stunt, Mega Ramp Car Stunts GT Racing |\n"
                    "| Road simulation | Complete a route or delivery intact | Euro Truck Driving, City Bus Simulator Driving Games |\n"
                    "| Off-road crawling | Balance over rock and mud without flipping | Offroad Jeep 2026 |\n"
                    "| Delivery under clock | Hit checkpoints before time runs out | City Delivery Rider Simulator |\n"
                    "| Arcade drifting | Hold a drift through traffic and keep the run alive | Drifty Road Rush |\n\n"
                    "Tug Pull Crash Challenge is the outlier: it is a tug-of-war arena where "
                    "customised cars fight for control rather than race a course. Worth knowing "
                    "before you load it expecting a track.\n\n"
                    "The split matters because these games fail differently. Stunt games punish a "
                    "bad angle; simulators punish impatience; delivery games punish bad routing. "
                    "If one of those frustrations sounds worse than the others, that is the family "
                    "to avoid."
                ),
            },
            {
                "h2": "Stunt Tracks or Road Simulation — Which Do You Want?",
                "body": (
                    "This is the single most useful question on this page.\n\n"
                    "**Choose stunt tracks if** you enjoy retrying a short segment until it is clean. "
                    "Impossible Car Stunt and Mega Ramp Car Stunts GT Racing are built on ramps, "
                    "zigzag roads and sky-high courses where falling is the normal outcome of a "
                    "first attempt. The reward is execution, not distance.\n\n"
                    "**Choose road simulation if** you want a task rather than a challenge. Euro "
                    "Truck Driving gives you a cab, cargo and a route; City Bus Simulator Driving "
                    "Games gives you a bus and a schedule. Neither is trying to thrill you. They are "
                    "trying to let you do a job competently, which is a specific and real pleasure.\n\n"
                    "**Choose off-road if** you like low-speed control. Offroad Jeep 2026 is about "
                    "balance and traction over rocks and mud — the opposite of a ramp game. Progress "
                    "is slow and deliberate.\n\n"
                    "**Choose drift arcade if** you want one clean skill to chase. Drifty Road Rush "
                    "is about holding a corner through traffic, and the whole game is that moment "
                    "repeated at higher stakes."
                ),
            },
            {
                "h2": "How Do You Control These Driving Games in a Browser?",
                "body": (
                    "Controls vary by title and it is worth checking before you commit, because "
                    "driving games are the one genre where a control mismatch ruins the experience.\n\n"
                    "- **Keyboard steering** (arrows or WASD) is the standard for the simulator-style "
                    "titles, where throttle and steering need to be held rather than tapped.\n"
                    "- **Click and hold** appears in the more arcade-leaning titles, where the car "
                    "essentially drives itself and you steer the idea.\n"
                    "- **Touch** works on most of them, but fine steering — off-road crawling, tight "
                    "drifts — is noticeably harder with a finger on glass than with keys.\n\n"
                    "One consistent caveat across the shelf: these games run in an embedded "
                    "third-party player, so if the frame fails to load, refresh before concluding "
                    "the game is broken. And because none of them require an account, there is no "
                    "cloud save — progress lives in local browser storage."
                ),
            },
            {
                "h2": "Which Driving Game Is the Gentlest Start?",
                "body": (
                    "If you have not played a browser driving game before, the ramp games will "
                    "probably frustrate you and the simulators will probably bore you. The middle "
                    "ground is narrower than it looks.\n\n"
                    "- **City Delivery Rider Simulator** is the most readable start: checkpoints give "
                    "you a clear next objective, a timer gives the session a shape, and the "
                    "motorcycle handles quickly enough to feel responsive without demanding "
                    "precision.\n"
                    "- **Drifty Road Rush** is the better start if you want to learn one skill. It "
                    "asks for drifting and nothing else, so improvement is easy to feel.\n"
                    "- **Euro Truck Driving** is the right start if you play games to unwind. It is "
                    "the least demanding title here in terms of reaction speed.\n\n"
                    "Save Impossible Car Stunt and Mega Ramp Car Stunts GT Racing for when you want "
                    "to be tested. They are the two titles where a first session is expected to end "
                    "in a fall, repeatedly, and that is the design rather than a flaw."
                ),
            },
        ],
        "faq": [
            {"q": "Are these racing games free?",
             "a": "Yes. All eight are free to play in the browser with no download, no account and no "
                  "payment."},
            {"q": "Which free driving game is best for beginners?",
             "a": "City Delivery Rider Simulator is the most readable: checkpoints show the route, a "
                  "timer gives structure, and the bike responds quickly without demanding precision."},
            {"q": "Do these games need a keyboard?",
             "a": "The simulator-style titles are much better with keyboard steering. Arcade-leaning "
                  "titles often work with click or hold, and most accept touch, though fine steering "
                  "is harder on a touchscreen."},
            {"q": "Is there a truck driving game?",
             "a": "Yes — Euro Truck Driving puts you in a European truck cab with cargo and delivery "
                  "routes. It plays as a calm road simulator rather than a racing game."},
            {"q": "Is there a bus driving game?",
             "a": "Yes — City Bus Simulator Driving Games casts you as a city bus driver working "
                  "routes rather than racing opponents."},
            {"q": "What is Tug Pull Crash Challenge?",
             "a": "It is a tug-of-war arena where customised cars compete for control. It is not a "
                  "lap-based racer, so load it expecting a different format."},
            {"q": "Can I play these driving games on a phone?",
             "a": "Most support touch, but steering-heavy titles — off-road crawling and tight drifts "
                  "especially — are easier with a keyboard or mouse."},
            {"q": "Do racing games save my progress?",
             "a": "There is no account system, so progress is stored locally in the browser. Closing "
                  "the tab usually keeps it; clearing site data resets it."},
        ],
    },

    # ----------------------------------------------------------------- shooting
    {
        "slug": "shooting-games",
        "name": "Shooting Games",
        "h1": "Free Shooting Games",
        "title": "Free Shooting Games — 7 Browser Shooters, No Download",
        "description": (
            "Play 7 free browser shooting games: zombie wave defence, sniper rooftops, "
            "bullet-hell arcade, arena FPS and raft combat. No download, no sign-up."
        ),
        "lead": (
            "Seven free shooting games covering five different formats — wave defence, sniper "
            "defence, bullet-hell arcade, arena FPS and vehicle combat. All run in the browser "
            "with no download. None of them are realistic military simulators; they are short, "
            "arcade-shaped shooters built for repeat attempts."
        ),
        "include": ["shooting", "multiplayer"],
        "sections": [
            {
                "h2": "What Types of Shooting Games Are Here?",
                "body": (
                    "Seven titles, five formats. The format determines whether you need reflexes, "
                    "positioning or patience.\n\n"
                    "| Format | What the session looks like | Examples here |\n"
                    "| --- | --- | --- |\n"
                    "| Zombie wave defence | Hold a position against escalating waves | Tiny Zomby The Barricade, Zombie Shooter: Evil Outbreak |\n"
                    "| Sniper defence | Scope in, hold a rooftop, stop incoming waves | Sniper: Rooftop Defense |\n"
                    "| Bullet-hell arcade | Dodge patterns while returning fire | Monster SpaceShip Shooter |\n"
                    "| Arena FPS | Fast first-person combat in tight maps | GORILGO FPS: Online Shooter |\n"
                    "| Vehicle combat | Fight from a moving platform | Boat War Mayhem |\n\n"
                    "Countercraft: Nether Strike sits closest to a sandbox shooter: six weapons, "
                    "TNT chain reactions and five procedurally generated sectors, with Minecraft-style "
                    "mobs as the opposition.\n\n"
                    "The useful distinction is between shooters where you move and shooters where you "
                    "aim. Wave defence games are about managing a position; sniper games are about "
                    "target selection; bullet-hell is about reading patterns; arena FPS is about "
                    "movement. Picking the wrong one is why people bounce off a genre they thought "
                    "they liked."
                ),
            },
            {
                "h2": "Do You Need Fast Reflexes, or Can You Play Tactically?",
                "body": (
                    "Not all seven demand the same thing, and three of them reward planning more than "
                    "twitch speed.\n\n"
                    "- **Sniper: Rooftop Defense** is the most tactical. You hold a fixed position, "
                    "scope in and prioritise targets, earning medals and unlocking rifles as waves "
                    "progress. The skill is target order, not movement.\n"
                    "- **Tiny Zomby The Barricade** gives you a watchtower, a rifle and a wooden "
                    "fence. That fence is a resource: where you spend your defensive attention "
                    "matters more than how fast you click.\n"
                    "- **Boat War Mayhem** combines aiming with dodging on a moving raft, so it sits "
                    "between tactical and reflexive.\n"
                    "- **Monster SpaceShip Shooter** is the pure reflex test — laser trails and "
                    "projectiles to thread while a boss entity pressures you.\n"
                    "- **GORILGO FPS** and **Zombie Shooter: Evil Outbreak** are the fastest, with "
                    "procedural maps and breakable scenery that keep encounters unpredictable.\n\n"
                    "If you have a trackpad rather than a mouse, start with the sniper and wave "
                    "defence titles. Precision aiming is the wrong first test on a trackpad."
                ),
            },
            {
                "h2": "Is There Real Online Multiplayer?",
                "body": (
                    "One title on this shelf is presented as online: **GORILGO FPS: Online Shooter**, "
                    "a fast-paced 3D first-person shooter built around chaotic battles. It is "
                    "labelled as an online shooter by its publisher, and it is the only title here "
                    "that advertises networked play.\n\n"
                    "An honest caveat: browser shooters hosted through third-party platforms "
                    "depend on that platform's servers and lobby population. If a match does not "
                    "fill, the limitation is on the hosting side rather than your connection, and "
                    "there is nothing to configure on your end. Treat any embedded online shooter as "
                    "something that may play like a solo experience at quiet hours.\n\n"
                    "The other six titles are single-player by design. If you specifically want to "
                    "play with another person on the same device, the sports shelf has local "
                    "two-player options — VOLLEY CLASH supports local two-player, and Snow Rush 3D "
                    "on the arcade shelf runs with 1 or 2 players."
                ),
            },
            {
                "h2": "Are These Shooting Games Suitable for Younger Players?",
                "body": (
                    "This is the one shelf in the collection where the answer is genuinely "
                    "conditional. The games are arcade shooters rather than realistic military "
                    "simulations — the opposition is zombies, drones, monsters and blocky "
                    "Minecraft-style mobs — but the core action is still pointing a weapon at "
                    "targets and defeating them.\n\n"
                    "Content notes worth knowing before handing over a device:\n\n"
                    "- **Zombie-themed titles** (Tiny Zomby The Barricade, Zombie Shooter: Evil "
                    "Outbreak) use infected enemies and survival-horror framing. Older children "
                    "usually handle it; younger ones may not.\n"
                    "- **War-themed titles** (Boat War Mayhem, Tank-style combat on the adventure "
                    "shelf) use military framing and explosive effects.\n"
                    "- **Countercraft: Nether Strike** is stylised and blocky, which makes it "
                    "visually the softest of the group despite the weapon count.\n\n"
                    "The other factor is ads. These games are free because an ad network supports "
                    "them, so ads appear around the frame. Supervision is a reasonable default here, "
                    "more so than on the puzzle shelf."
                ),
            },
        ],
        "faq": [
            {"q": "Are these shooting games free?",
             "a": "Yes. All seven are free in the browser with no download, no account and no "
                  "payment."},
            {"q": "Which shooting game is easiest to start with?",
             "a": "Sniper: Rooftop Defense is the most forgiving entry point — you hold a fixed "
                  "position and prioritise targets rather than move and aim at the same time."},
            {"q": "Is GORILGO FPS actually online multiplayer?",
             "a": "It is published as an online shooter and is the only title here advertising "
                  "networked play. Lobby population depends on the hosting platform, so quiet hours "
                  "can feel like solo play."},
            {"q": "Do I need a mouse to play these?",
             "a": "Strongly recommended for the aiming-based titles. Sniper and wave defence games "
                  "are noticeably harder on a trackpad or touchscreen."},
            {"q": "Are there zombie shooting games?",
             "a": "Yes — Tiny Zomby The Barricade puts you on a watchtower behind a wooden fence, and "
                  "Zombie Shooter: Evil Outbreak spans five infected locations with six weapons and "
                  "procedural maps."},
            {"q": "What is Countercraft: Nether Strike?",
             "a": "A stylised shooter against Minecraft-style mobs, with six weapons, TNT chain "
                  "reactions and five procedurally generated sectors."},
            {"q": "Are these games suitable for children?",
             "a": "Content is stylised rather than realistic, but the action is still combat. Zombie "
                  "and war themes make it a conditional pick — parents should check the game page "
                  "first."},
            {"q": "Do these games save progress?",
             "a": "There is no account system, so progress is stored locally in the browser. Clearing "
                  "site data resets it."},
        ],
    },

    # --------------------------------------------------------------- simulator
    {
        "slug": "simulator-games",
        "name": "Simulator Games",
        "h1": "Free Simulator & Builder Games",
        "title": "Free Simulator Games — 4 Browser Builder Titles, No Download",
        "description": (
            "Play 4 free simulator and builder games in your browser: demolition tycoon, "
            "chip factory line, aura farming and a giant crusher. No download, no sign-up."
        ),
        "lead": (
            "Four free simulator games built around the same promise: a small action repeated "
            "until it turns into visible progress. Two of them are clicker-style — hold, smash, "
            "upgrade — and two are production lines where the loop is a sequence of steps. All "
            "run in the browser with nothing to install."
        ),
        "include": ["clicker", "cooking"],
        "sections": [
            {
                "h2": "What Is a Simulator Game Doing in a Browser?",
                "body": (
                    "Simulator games traditionally meant deep management systems: logistics, "
                    "economies, spreadsheets with a graphics layer. The four titles here are the "
                    "opposite end of that spectrum — they simulate one job, at one scale, with one "
                    "input.\n\n"
                    "That narrowing is what makes them work in a browser tab. There is no save "
                    "management, no tutorial campaign, no prerequisite knowledge. You load the page, "
                    "you perform the job, numbers go up.\n\n"
                    "The trade-off is depth. None of these will hold a player who wants to optimise "
                    "a supply chain across a hundred variables. They are built for the satisfaction "
                    "of doing a task well and watching it compound — closer to a toy than a "
                    "management game, and honest about it."
                ),
            },
            {
                "h2": "Clicker Progression vs Production Line: Two Different Loops",
                "body": (
                    "The shelf splits into two mechanics that feel different even though both end in "
                    "upgrades.\n\n"
                    "| Game | The loop | What you spend coins on |\n"
                    "| --- | --- | --- |\n"
                    "| Demolition Tycoon 3D | Hold to smash buildings, collect coins | Power, speed, profit, critical hits |\n"
                    "| Giant Crusher: Destroy & Grow | Smash crates and buildings, collect coins | Power, attack speed, coin earnings, movement, critical hits |\n"
                    "| AURA FARMER: Presidents | Collect power, upgrade abilities | Abilities and aura |\n"
                    "| Chips Bakery Simulator | Six-stage chip production line | Capacity at each stage of the line |\n\n"
                    "**Hold-to-earn clickers.** Demolition Tycoon 3D, Giant Crusher: Destroy & Grow "
                    "and AURA FARMER: Presidents all work the same way: you hold an input, the target "
                    "takes damage, coins drop, and you spend coins on multipliers. The decision layer "
                    "is entirely in the upgrade screen. Demolition Tycoon 3D states its scale openly "
                    "— 80 contracts across 7 districts and 7 machines including the Titan crusher — "
                    "and adds a wrinkle where wood, brick, concrete, metal and glass behave "
                    "differently under impact.\n\n"
                    "**Production lines.** Chips Bakery Simulator is the other shape: wash the "
                    "potatoes, slice them, fry them golden, season, bag and sell. Six stages, each a "
                    "click or swipe, and the money from step six pays for capacity in the earlier "
                    "steps. There is no aiming and no timing — the skill is noticing which stage is "
                    "the bottleneck.\n\n"
                    "The practical difference: clickers reward patience and let you play with one "
                    "hand. Production lines ask you to actually watch the flow, and a stalled line "
                    "is the feedback you are meant to read."
                ),
            },
            {
                "h2": "Which Upgrade Should You Buy First?",
                "body": (
                    "Every one of these games has the same trap: four or five upgrade tracks that "
                    "all look useful, and a limited coin balance. The general rule borrowed from "
                    "production management applies here — upgrade the constraint, not the favourite.\n\n"
                    "- **If progress has stalled on a specific target, buy power or damage.** In "
                    "Demolition Tycoon 3D and Giant Crusher, a building that barely breaks means "
                    "damage is the bottleneck and no amount of extra income fixes it.\n"
                    "- **If each hit already does real damage, buy speed.** More actions per minute "
                    "compounds the gain you already have.\n"
                    "- **If the pace is comfortable, buy profit or coin earnings.** These multiply "
                    "income without changing how the game plays, so they are a multiplier rather "
                    "than a fix.\n"
                    "- **Buy critical-hit chance last.** It adds variance rather than reliability, "
                    "which is fine as seasoning and poor as a foundation.\n\n"
                    "In Chips Bakery Simulator the same logic applies to stages instead of stats: if "
                    "slices pile up waiting for the fryer, frying capacity is the constraint and "
                    "upgrading washing will not help."
                ),
            },
            {
                "h2": "How Long Does Progress Take to Show?",
                "body": (
                    "Faster than in a management sim, slower than in an arcade game — and this is "
                    "the honest reason these titles work as decompression games.\n\n"
                    "In the clicker titles the first upgrade usually arrives within a session, which "
                    "is what makes the loop feel like it is rewarding you. Later upgrades take "
                    "longer, and that is the point where players either settle in or bounce off. "
                    "If you find yourself waiting rather than playing, the better move is to switch "
                    "titles rather than push through.\n\n"
                    "Chips Bakery Simulator runs on its own pace because there is no level timer "
                    "forcing a deadline. You can leave the tab open, come back, and the line is "
                    "still partway through a batch — so a session can be five minutes or twenty "
                    "without penalty.\n\n"
                    "None of these games punish idleness with a fail state. That is a design "
                    "choice, not an oversight: they are built to be interruptible, which is exactly "
                    "what makes them viable in a browser tab."
                ),
            },
        ],
        "faq": [
            {"q": "Are these simulator games free?",
             "a": "Yes. All four are free in the browser with no download, no account and no "
                  "payment."},
            {"q": "Which simulator game should I start with?",
             "a": "Chips Bakery Simulator is the clearest: six visible stages, immediate feedback and "
                  "no fail state. Demolition Tycoon 3D is the better pick if you want destruction "
                  "rather than production."},
            {"q": "Do these games require a lot of time?",
             "a": "No. They are built to be interruptible — no level timers and no punishment for "
                  "walking away. A useful session can be five minutes."},
            {"q": "Can I lose in these games?",
             "a": "There is no punishing fail state in this group. The loop is produce, earn, "
                  "upgrade; a slow player is not eliminated."},
            {"q": "What should I upgrade first in Demolition Tycoon 3D?",
             "a": "Upgrade whatever is blocking you: power if buildings barely break, speed if hits "
                  "feel slow, then profit and critical hits once the pace is acceptable."},
            {"q": "Do the materials in Demolition Tycoon 3D matter?",
             "a": "Yes. Wood, brick, concrete, metal and glass respond differently to impact, so a "
                  "structure is not one uniform health bar."},
            {"q": "Do these games work on mobile?",
             "a": "Most use click or hold input that maps to touch. Check the individual game page, "
                  "since support varies by title."},
            {"q": "Does progress save?",
             "a": "There is no account system, so progress lives in local browser storage. Closing "
                  "the tab usually keeps it; clearing site data resets the run."},
        ],
    },

    # --------------------------------------------------------- adventure & sports
    {
        "slug": "adventure-games",
        "name": "Adventure Games",
        "h1": "Free Adventure & Sports Games",
        "title": "Free Adventure Games — 9 Browser Titles With Sports and Exploration",
        "description": (
            "Play 9 free browser adventure and sports games: precision climbs, sci-fi survival, "
            "tank combat, volleyball with local two-player and extreme motorsport."
        ),
        "lead": (
            "Nine free games built on movement rather than score — climbing, escaping, surviving, "
            "serving and racing. Half are about getting somewhere difficult without falling; the "
            "other half are about performing a sport under pressure. All load in the browser with "
            "no download."
        ),
        "include": ["adventure", "sports", "girls"],
        "sections": [
            {
                "h2": "What's in This Adventure and Sports Mix?",
                "body": (
                    "The shelf is deliberately mixed, because the games share a physical premise: "
                    "you control a body or a vehicle in a space that pushes back.\n\n"
                    "| Type | What you do | Examples here |\n"
                    "| --- | --- | --- |\n"
                    "| Precision climbing | Ascend or traverse without falling | The High Climb, Escape the Giant School 3D |\n"
                    "| Survival combat | Hold out against waves on a hostile map | Project VOID, Tank War Battle Game |\n"
                    "| Puzzle-adventure | Route through a hazard-filled maze | Maze Bomber |\n"
                    "| Sports | Win a match or a course | VOLLEY CLASH, Extreme Quad Bike Racing, Extreme Motorcycle Simulator |\n"
                    "| Life simulation | Explore and build freely | Brookhaven Real Life |\n\n"
                    "Two of these deserve a specific note. Escape the Giant School 3D shrinks you into "
                    "a giant school and turns classroom objects into a 3D parkour course, which makes "
                    "it the most playful level design on the shelf. Project VOID is a sci-fi roguelike "
                    "survival game — hostile drones in waves, Void Skulls to collect, abilities to "
                    "upgrade between waves — so it is the one title here with a build to develop."
                ),
            },
            {
                "h2": "Where Is There Real Two-Player Support?",
                "body": (
                    "Most of this shelf is single-player, and it is better to say so plainly than to "
                    "let you load a game hoping for a second controller.\n\n"
                    "- **VOLLEY CLASH** supports local two-player, and also offers AI opponents across "
                    "five difficulty levels. This is the clearest local multiplayer pick here.\n"
                    "- **Snow Rush 3D** on the arcade shelf is playable in both 1 and 2 player mode, "
                    "and **Geometry Vibes X Ball** supports 1–4 player races on one keyboard — worth "
                    "knowing if you are specifically looking for same-device play.\n"
                    "- Everything else in this collection is single-player: The High Climb, Project "
                    "VOID, Maze Bomber, Tank War Battle Game, Escape the Giant School 3D, Extreme "
                    "Quad Bike Racing, Extreme Motorcycle Simulator and Brookhaven Real Life.\n\n"
                    "There is no networked multiplayer anywhere in this group, so treat browser "
                    "co-op as a same-device feature rather than an online one."
                ),
            },
            {
                "h2": "Precision Platforming or Casual Exploration?",
                "body": (
                    "This is the fork in the shelf, and it is a fork about temperament rather than "
                    "skill.\n\n"
                    "**Precision platforming** asks you to repeat a short sequence until it is clean. "
                    "The High Climb is explicit about the deal: one wrong move means a fall back to "
                    "the start of an endless vertical course. Escape the Giant School 3D applies the "
                    "same pressure to a playful obstacle course. These games are satisfying in the "
                    "way a clean rep is satisfying — the reward is the execution, not the distance "
                    "travelled.\n\n"
                    "**Casual exploration** asks nothing of you except that you look around. "
                    "Brookhaven Real Life lets you design a home and wander a colourful city. "
                    "Extreme Motorcycle Simulator gives you tasks in a city without a hard "
                    "competitive frame. These are the titles to load when you want to be somewhere "
                    "rather than beat something.\n\n"
                    "If you know which of those two sentences describes your evening, you already "
                    "know which half of this shelf to open."
                ),
            },
            {
                "h2": "Which One Should You Start With?",
                "body": (
                    "Three honest recommendations depending on what you want out of the next ten "
                    "minutes.\n\n"
                    "- **For a clean skill challenge:** The High Climb. The rule set fits in one "
                    "sentence, the failure is immediate and visible, and improvement is measurable "
                    "because you either reach higher or you do not.\n"
                    "- **For a game with a build:** Project VOID. Waves, collectible Void Skulls and "
                    "between-wave upgrades give it more structure than the other survival title here, "
                    "and the sci-fi setting keeps it distinct from the war-themed tank game.\n"
                    "- **For something to play with someone else:** VOLLEY CLASH. Local two-player "
                    "plus five AI difficulty levels makes it the only title on this shelf that "
                    "scales to a second person sitting next to you.\n\n"
                    "If none of those fit, Maze Bomber is the odd-one-in that works for almost "
                    "anyone: place bombs, open a path, reach the exit, repeat — the whole game is "
                    "the placement decision."
                ),
            },
        ],
        "faq": [
            {"q": "Are these adventure games free?",
             "a": "Yes. All nine are free in the browser with no download, no account and no "
                  "payment."},
            {"q": "Which games support two players on one device?",
             "a": "VOLLEY CLASH supports local two-player. On the arcade shelf, Snow Rush 3D runs in "
                  "1 or 2 player mode and Geometry Vibes X Ball supports 1–4 player races on one "
                  "keyboard."},
            {"q": "Is there online multiplayer in these games?",
             "a": "No. This group is single-player or same-device only. The one title advertised as "
                  "online is GORILGO FPS on the shooting shelf."},
            {"q": "What is Project VOID?",
             "a": "A sci-fi roguelike survival game: fight waves of hostile drones on an alien world, "
                  "collect Void Skulls and upgrade abilities between waves."},
            {"q": "Is The High Climb hard?",
             "a": "It is designed to be punishing — one wrong move sends you back to the start of an "
                  "endless vertical course. Precision and timing matter more than speed."},
            {"q": "Is there a sports game with difficulty settings?",
             "a": "VOLLEY CLASH offers five AI difficulty levels plus local two-player, so it is the "
                  "most adjustable title on this shelf."},
            {"q": "Do these games work on mobile?",
             "a": "Most support touch input, but precision platformers and vehicle steering are "
                  "easier with keyboard or mouse. Check the individual game page."},
            {"q": "Do adventure games save progress?",
             "a": "There is no account system, so progress is stored locally in the browser. Clearing "
                  "site data resets it."},
        ],
    },
]


def main():
    with open(DATA, "r", encoding="utf-8-sig") as f:
        data = json.load(f)

    for cat in CATEGORIES:
        cat["date"] = DATE

    data["categories"] = CATEGORIES

    with open(DATA, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    by_slug = {g["slug"]: g for g in data["games"]}
    for cat in CATEGORIES:
        n = sum(1 for g in data["games"] if g["category"] in cat["include"])
        words = sum(len(s["body"].split()) for s in cat["sections"])
        words += sum(len(f["q"].split()) + len(f["a"].split()) for f in cat["faq"])
        print(f"[cat] {cat['slug']:22} games={n:2d}  editorial_words={words}")

    total = sum(1 for g in data["games"] if any(g["category"] in c["include"] for c in CATEGORIES))
    print(f"[cat] covered {total}/{len(data['games'])} games")
    return 0


if __name__ == "__main__":
    sys.exit(main())
