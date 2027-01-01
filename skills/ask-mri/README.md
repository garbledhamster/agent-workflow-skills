# Ask MRI

An independent knowledge skill for learning from historical Geek Squad MRI workflows and designing original Windows support utilities. Use it for an application, suite, CLI, or script, and test the result against the Windows environment where it will run.

## Install the skill alone

Create an `ask-mri` folder in your agent's skills directory. Copy `SKILL.md` and the `agents/` and `references/` directories into it. Start a fresh session if your agent needs to reload its skills, then invoke `$ask-mri`.

Every core reference lives in this folder. You can use the skill with an empty utility library and keep the tools you build in your own project.

## Add utilities when you want them

The [optional utility library](utilities/) lists the runnable tools. Copy the whole folder if you want the collection, or download an individual tool and run it without the skill. Each entry states what it reads or changes, its prerequisites, and its tested platforms. Installing the skill loads guidance. Running a utility is a separate action.

## Example request

> Use $ask-mri to design a read-only Windows tool that distinguishes a missing event source from an empty result. Give me the smallest useful CLI and an observable check for each state.
