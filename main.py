"""
Demo runner for the Kaggle project
"""
from agents.supervisor_agent import SupervisorAgent
from pathlib import Path


if __name__ == '__main__':
data_dir = Path('data')
old = data_dir / 'old_contract.pdf'
new = data_dir / 'new_contract.pdf'
if not old.exists() or not new.exists():
print('Place old_contract.pdf and new_contract.pdf inside the data/ folder and re-run.')
else:
sup = SupervisorAgent(out_dir='outputs')
sup.run(str(old), str(new))