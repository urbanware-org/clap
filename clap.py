#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# Clap - Command-line argument parser module
# Copyright (c) 2026 by Ralf Kilian
# Distributed under the MIT License (https://opensource.org/licenses/MIT)
#
# GitHub: https://github.com/urbanware-org/clap
# GitLab: https://gitlab.com/urbanware-org/clap
#

__version__ = "1.3.0"


try:
    import argparse
except ImportError as e:
    raise ImportError(
        "The module 'argparse' cannot be imported and 'optparse' is no "
        "longer supported") from e


def get_version():
    """
        Return the version of this module.
    """
    return __version__


class Parser:
    """
        Project independent command-line argument parser class.
    """

    def __init__(self):
        self.__arg_parser = argparse.ArgumentParser(add_help=False)
        self.__arg_grp_req = \
            self.__arg_parser.add_argument_group("required arguments")
        self.__arg_grp_opt = \
            self.__arg_parser.add_argument_group("optional arguments")

    def add_value(self, arg_short, arg_long, arg_help, arg_dest, arg_default,
                  arg_required, arg_type=None):
        """
            Add an argument that expects a single user-defined value.

            In versions prior 1.3.0, the method was called 'add_avalue', but
            was renamed to 'add_value'.
        """
        kwargs = {"help": arg_help, "dest": arg_dest, "default": arg_default}

        # If 'arg_type' is given, it is used to convert the value. Otherwise,
        # a number (integer or float) as the default value causes the value
        # to be converted to the same type.
        if arg_type is not None:
            kwargs["type"] = arg_type

        if arg_default is not None:
            is_number = isinstance(arg_default, (int, float)) \
                and not isinstance(arg_default, bool)

            if is_number:
                quotes = ""
                # Make a value given on the command line the same type as the
                # default value, unless a type was given explicitly
                kwargs.setdefault("type", type(arg_default))
            else:
                quotes = "'"

            # Let 'argparse' insert the default value itself, so that a '%' in
            # the value is not interpreted as a format specifier
            default_text = f"default is {quotes}%(default)s{quotes}"

            help_text = arg_help.rstrip()
            if help_text.endswith(")"):
                help_text = f"{help_text[:-1]}, {default_text})"
            else:
                help_text = f"{help_text} ({default_text})"

            kwargs["help"] = help_text

        self.__add(arg_short, arg_long, arg_required, **kwargs)

    # Keep the method name from versions prior 1.3.0 (so both can be used)
    # for backwards compatibility
    add_avalue = add_value

    def add_predef(self, arg_short, arg_long, arg_help, arg_dest, arg_choices,
                   arg_required):
        """
            Add an argument that expects a certain predefined value.
        """
        self.__add(arg_short, arg_long, arg_required, help=arg_help,
                   dest=arg_dest, choices=arg_choices)

    def add_switch(self, arg_short, arg_long, arg_help, arg_dest, arg_store,
                   arg_required):
        """
            Add an argument that does not expect anything, but returns a
            boolean value.
        """
        if arg_store:
            arg_store = "store_true"
        else:
            arg_store = "store_false"

        self.__add(arg_short, arg_long, arg_required, help=arg_help,
                   dest=arg_dest, action=arg_store)

    def dependency(self, arg_name, arg_value, depends_on):
        """
            Raise a ValueError if the argument 'arg_name' depends on another
            given by 'depends_on'.
        """
        if depends_on is not None:
            if arg_value is None or str(arg_value) == "":
                raise ValueError(
                    f"The '{arg_name}' argument depends on '{depends_on}'.")

    def error(self, obj):
        """
            Raise an error and cause the argument parser to print the error
            message.
        """
        if isinstance(obj, str):
            obj = obj.strip()

        self.__arg_parser.error(obj)

    def parse_args(self):
        """
            Parse and return the command-line arguments.
        """
        return self.__arg_parser.parse_args()

    def print_help(self):
        """
            Print the usage, description, argument details and epilog.
        """
        self.__arg_parser.print_help()

    def set_description(self, string):
        """
            Set the description text.
        """
        self.__arg_parser.description = string.strip()

    def set_epilog(self, string):
        """
            Set the epilog text.
        """
        self.__arg_parser.epilog = string.strip()

    def __add(self, arg_short, arg_long, arg_required, **kwargs):
        """
            Add an argument to the required or the optional group.
        """
        if arg_required:
            obj = self.__arg_grp_req
        else:
            obj = self.__arg_grp_opt

        if arg_short is None:
            names = [arg_long]
        else:
            names = [arg_short, arg_long]

        obj.add_argument(*names, required=arg_required, **kwargs)
