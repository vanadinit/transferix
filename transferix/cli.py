from argparse import ArgumentParser

from transferix.keys import generate_api_token, delete_api_token, list_api_tokens


def api_token():
    parser = ArgumentParser(prog='transferix_api_token')
    subparsers = parser.add_subparsers(dest='command', required=True)

    parser_create = subparsers.add_parser('create', help='Create a new API token')
    parser_create.add_argument('name', help='Token identifier')
    parser_create.add_argument('--valid-for', type=int, default=0,
                               help='For how many days the token is valid (default 0 = forever)')
    parser_create.set_defaults(func=lambda args: print(
        generate_api_token(name=args.name, valid_for=args.valid_for * 60 * 60 * 24)
    ))

    parser_delete = subparsers.add_parser('delete', help='Delete an API token')
    parser_delete.add_argument('name', help='Token identifier')
    parser_delete.set_defaults(func=lambda args: delete_api_token(name=args.name))

    parser_list = subparsers.add_parser('list', help='List all API tokens')
    parser_list.add_argument('--format', default='table', choices=['table', 'json'],
                             help='select output format, default: table')
    parser_list.set_defaults(func=lambda args: list_api_tokens(fmt=args.format))

    _args = parser.parse_args()
    _args.func(_args)
