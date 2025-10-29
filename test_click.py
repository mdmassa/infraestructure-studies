import click

@click.command()
@click.option('--name', prompt='Name', help='Hello world')

def hello(name):
    click.echo(f'Olá {name}')

if __name__ == '__main__':
    hello()