from argparse import ArgumentParser

from transferix.keys import generate_api_token


def create_api_token():
    parser = ArgumentParser()
    parser.add_argument('name', help='Token identifier')
    parser.add_argument('--valid-for', type=int, default=0,
                        help='For how many days the token is valid (default 0 = forever)')
    args = parser.parse_args()
    token = generate_api_token(name=args.name, valid_for=args.valid_for)
    print(token)
